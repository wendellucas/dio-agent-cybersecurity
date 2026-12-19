# Exemplo de login vulneravel a SQL Injection para testes em laboratorio.
# Nao usar em producao.

import sqlite3


def criar_banco_laboratorio() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )
    cursor.executemany(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        [
            ("admin", "AdminLab#2026", "administrador"),
            ("estudante", "DioLab#123", "estudante"),
        ],
    )
    conn.commit()
    return conn


def autenticar_usuario(conn: sqlite3.Connection, username: str, password: str):
    # Falha intencional: monta o SQL juntando o que o usuario digitou
    cursor = conn.cursor()
    query = (
        "SELECT id, username, role FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    return cursor.fetchone()


def main() -> None:
    conn = criar_banco_laboratorio()
    print("=== Login do laboratorio (versao vulneravel) ===")
    usuario = input("Usuario: ")
    senha = input("Senha: ")

    resultado = autenticar_usuario(conn, usuario, senha)
    if resultado:
        print(f"Acesso permitido! Ola, {resultado[1]} ({resultado[2]}).")
    else:
        print("Usuario ou senha invalidos.")

    conn.close()


if __name__ == "__main__":
    main()
