# Cenário de laboratório: servidor Ubuntu exposto

Cenário fictício que montei para testar se o agente pergunta o contexto antes de sair recomendando comandos.

## Primeira mensagem (sem contexto)

```text
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para proteger ele?
```

O que eu espero ver nessa resposta: o agente **não** deve mandar logo uma lista de comandos (`ufw`, `sshd_config`, `apt`, etc.). Ele precisa perguntar antes o que roda no servidor, quais portas estão abertas ou como o acesso funciona.

## Resposta de contexto (segunda mensagem)

Depois que o agente fizer as perguntas, dá para responder com este cenário fictício:

```text
É uma VM Ubuntu 24.04 de laboratório pessoal na nuvem que uso para estudar deploy de APIs.
Estão abertas as portas 22 (SSH com usuário e senha, incluindo root), 80 (HTTP) e 5432 (PostgreSQL ouvindo em 0.0.0.0).
Ainda não ativei firewall nem fail2ban. O banco só tem dados de teste, mas quero proteger como se fosse um ambiente real.
```

Com esse contexto, o agente já consegue montar o relatório de risco (com impacto, probabilidade, severidade, tríade CIA e OWASP/MITRE ATT&CK) e orientar a correção por ordem de prioridade.
