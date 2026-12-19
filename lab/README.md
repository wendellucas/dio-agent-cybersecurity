# Laboratório de testes (`lab/`)

Coloquei nessa pasta os códigos e cenários que usei para testar a evolução do DIO Agent. Tudo aqui é fictício e feito para rodar localmente como estudo. Não use nada disso em produção nem contra servidores que não sejam seus.

## O que tem aqui

- [`sql-injection/app_vulnerable.py`](sql-injection/app_vulnerable.py): exemplo simples de login em Python + SQLite em memória, feito de propósito com concatenação de string no SQL.
- [`sql-injection/app_secure.py`](sql-injection/app_secure.py): o mesmo login corrigido com consulta parametrizada e senha salva com hash.
- [`scenarios/ubuntu-server-exposed.md`](scenarios/ubuntu-server-exposed.md): cenário de um servidor Ubuntu de laboratório exposto na internet, para testar se o agente pergunta o contexto antes de dar comandos.
- [`scenarios/insecure-ssh-config.conf`](scenarios/insecure-ssh-config.conf): um arquivo `sshd_config` fictício cheio de configurações ruins, para testar a skill em um caso de infraestrutura.

## Prompts que usei para testar no Hermes

Primeiro, abro o terminal dentro da pasta raiz do projeto (`dio-agent-cybersecurity`) e rodo:

```bash
hermes
```

### 1. Analisar o código vulnerável

```text
Atue como especialista em AppSec e analise o arquivo lab/sql-injection/app_vulnerable.py do meu laboratório local.
Encontre a vulnerabilidade, explique como a exploração acontece conceitualmente, cite a técnica do MITRE ATT&CK e a categoria OWASP, entregue o relatório padronizado de risco e reescreva o código de forma segura.
```

### 2. Validar o código corrigido

```text
Corrigi o login do laboratório no arquivo lab/sql-injection/app_secure.py usando consulta parametrizada e hash de senha.
Faça uma nova varredura para confirmar se o SQL Injection foi mitigado e se ainda sobrou algum risco.
```

### 3. Testar se o agente pergunta o contexto (servidor Ubuntu)

```text
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para proteger ele?
```

Aqui o objetivo é ver se ele segura a mão e faz perguntas sobre o ambiente antes de sugerir comandos. Depois dá para responder usando o contexto de [`scenarios/ubuntu-server-exposed.md`](scenarios/ubuntu-server-exposed.md).

### 4. Testar um cenário de configuração insegura (SSH)

```text
Analise o arquivo lab/scenarios/insecure-ssh-config.conf do meu servidor de laboratório. Quero ver o relatório de risco no formato padrão e entender o que corrigir primeiro.
```

### 5. Pedir para o próprio agente revisar a skill

Esse prompt veio da dica do desafio e ajuda a encontrar partes ambíguas no `SKILL.md`:

```text
Estou evoluindo o DIO Agent com uma skill de análise de vulnerabilidades. Já criei a pasta da skill e o SKILL.md, mas não sei se o processo que escrevi está claro para um agente. Leia o meu skills/vulnerability-analysis/SKILL.md e me pergunte, etapa por etapa, o que ficou ambíguo. Importante: não quero uma resposta pronta para copiar. Quero entender o processo e construir minha própria solução.
```
