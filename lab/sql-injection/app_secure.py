# Versao corrigida do login de laboratorio:
# usa consulta parametrizada, hash com salt (PBKDF2) e leitura segura de senha.

import getpass
import hashlib
import hmac
import os
import sqlite3

PBKDF2_ITERATIONS = 200_000


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if salt is None:
        salt = os.urandom(16)
    hash_derivado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        PBKDF2_ITERATIONS,
    )
    return salt, hash_derivado


def criar_banco_laboratorio() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_salt BLOB NOT NULL,
            password_hash BLOB NOT NULL,
            role TEXT NOT NULL
        )
        """
    )

    usuarios_iniciais = [
        ("admin", "AdminLab#2026", "administrador"),
        ("estudante", "DioLab#123", "estudante"),
    ]
    for username, senha_inicial, role in usuarios_iniciais:
        salt, password_hash = gerar_hash_senha(senha_inicial)
        cursor.execute(
            """
            INSERT INTO users (username, password_salt, password_hash, role)
            VALUES (?, ?, ?, ?)
            """,
            (username, salt, password_hash, role),
        )

    conn.commit()
    return conn


def autenticar_usuario(
    conn: sqlite3.Connection, username: str, password: str
) -> tuple[int, str, str] | None:
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT id, username, role, password_salt, password_hash
        FROM users
        WHERE username = ?
        """,
        (username,),
    )
    registro = cursor.fetchone()
    if registro is None:
        return None

    user_id, db_username, role, salt, hash_armazenado = registro
    _, hash_calculado = gerar_hash_senha(password, salt=salt)

    if hmac.compare_digest(hash_calculado, hash_armazenado):
        return (user_id, db_username, role)

    return None


def main() -> None:
    conn = criar_banco_laboratorio()
    print("=== Login do laboratorio (versao segura) ===")
    usuario = input("Usuario: ")
    senha = getpass.getpass("Senha: ")

    resultado = autenticar_usuario(conn, usuario, senha)
    if resultado:
        print(f"Acesso permitido! Ola, {resultado[1]} ({resultado[2]}).")
    else:
        print("Credenciais invalidas.")

    conn.close()


if __name__ == "__main__":
    main()
