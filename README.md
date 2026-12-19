# DIO Agent - Mentor de Cibersegurança

Este repositório é a minha entrega do desafio da DIO baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent). A proposta aqui foi pegar o agente original e especializar o comportamento dele para atuar como um mentor de cibersegurança, usando apenas arquivos em Markdown, sem treinar nenhum modelo.

## O que eu mudei e por quê

No dia a dia, quando a gente joga uma dúvida de segurança em um chat comum (tipo "tenho um servidor Ubuntu exposto na internet, o que eu faço?"), a resposta geralmente vem pronta, cheia de comandos para copiar e colar, sem nem saber o que roda no servidor.

Para fugir disso, eu adaptei o DIO Agent para agir mais parecido com um profissional de segurança:

- Primeiro ele pergunta o contexto do ambiente antes de sugerir qualquer comando.
- Depois ele separa o que é vulnerabilidade, o que é ameaça e qual é o risco real, usando a tríade CIA (Confidencialidade, Integridade e Disponibilidade).
- Na sequência, classifica impacto, probabilidade e severidade e cita referências conhecidas como OWASP Top 10 e MITRE ATT&CK.
- Por fim, explica como corrigir o problema e pede uma nova verificação para confirmar se a falha foi realmente resolvida.

Todos os testes que eu montei aqui rodam só em código local e cenários de laboratório.

## Melhoria que eu escolhi

Entre as ideias sugeridas no desafio, eu escolhi duas que combinam bem entre si:

1. **Padronizar a saída da análise de risco:** deixei um modelo fixo na skill para que toda análise traga sempre os mesmos campos (cenário, contexto, vulnerabilidade, ameaça, OWASP/MITRE ATT&CK, tríade CIA, impacto, probabilidade e severidade). Assim dá para comparar um problema de código com um problema de servidor usando o mesmo critério.
2. **Testar outros cenários além do SQL Injection:** além do `app_vulnerable.py` e do `app_secure.py`, criei um cenário aberto de servidor Ubuntu exposto e um arquivo fictício de configuração SSH insegura (`insecure-ssh-config.conf`) para ver como o agente se comporta em casos de infraestrutura.

## Arquivos que eu criei ou alterei

- [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) (criado): roteiro que o agente segue para fazer a análise de vulnerabilidades, com as regras defensivas, a obrigação de perguntar o contexto antes de passar comandos e o modelo fixo do relatório de risco.
- [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) (criado): explicação da skill voltada para quem lê o repositório.
- [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) (criado): arquivo de apoio com os conceitos básicos (vulnerabilidade, ameaça, risco, tríade CIA, tabela de severidade, referências OWASP/MITRE ATT&CK e boas práticas).
- [`agent/persona.md`](agent/persona.md) (alterado): adicionei o lado de mentor de cibersegurança e deixei claro que o agente não deve dar comandos sem contexto nem ajudar a atacar sistemas de terceiros.
- [`AGENTS.md`](AGENTS.md) (alterado): incluí o `security-basics.md` na base de conhecimento, registrei a skill `vulnerability-analysis` na tabela de skills e deixei explícito para o harness ler as skills direto da pasta `skills/` do projeto.
- [`lab/`](lab/README.md) (criado): pasta com os códigos e cenários fictícios que usei nos testes (`app_vulnerable.py`, `app_secure.py`, `ubuntu-server-exposed.md` e `insecure-ssh-config.conf`).
- `docs/evidencias/` (criado): prints dos testes reais rodando o agente no Hermes pelo terminal do VS Code.
- [`.gitignore`](.gitignore) (alterado): adicionei arquivos temporários de Python e SQLite para não sujar o repositório.

Um detalhe que percebi testando no Hermes: no primeiro teste, ele tentou procurar a skill no catálogo interno dele em vez de abrir o arquivo local da pasta `skills/`. Ajustei o texto do `AGENTS.md` para mandar ler direto o arquivo local do projeto, e aí passou a seguir a skill direitinho e perguntar o contexto antes de sugerir comandos.

## Como rodar no Hermes

O agente segue o padrão `AGENTS.md`, então funciona no Hermes e em outros harnesses compatíveis (como Google Antigravity, Claude Code, Codex e OpenCode).

1. Instale o Hermes pela documentação oficial: https://hermes-agent.nousresearch.com/docs
2. Clone este repositório e entre na pasta dele:

```bash
git clone https://github.com/wendellucas/dio-agent-cybersecurity.git
cd dio-agent-cybersecurity
```

3. Rode o Hermes **dentro da pasta do projeto** (onde fica o `AGENTS.md`). Se abrir o terminal em outra pasta, ele não carrega a persona nem as skills:

```bash
hermes
```

## Skills disponíveis no agente

Além das skills que já vêm no DIO Agent, agora existe a skill de análise de vulnerabilidades:

| Skill | Para que serve | Exemplo de pedido |
|-------|----------------|-------------------|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa código, servidores e configurações de laboratório, pergunta o contexto primeiro e gera o relatório de risco | "Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?" |
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Ajuda a destravar em desafios sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica termos e conceitos de forma simples | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Busca informações atuais com fontes | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre projetos e GitHub | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda a escolher os próximos passos na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

Mais detalhes sobre como a skill de segurança funciona estão em [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md).

## Como eu testei

Documentei o passo a passo e os prompts exatos em [`lab/README.md`](lab/README.md):

1. **Análise do login vulnerável:** pedi ao agente para revisar [`lab/sql-injection/app_vulnerable.py`](lab/sql-injection/app_vulnerable.py), explicar o SQL Injection, citar o MITRE ATT&CK e reescrever de forma segura.
2. **Validação da correção:** pedi uma nova análise em [`lab/sql-injection/app_secure.py`](lab/sql-injection/app_secure.py) (com consulta parametrizada e hash de senha) para confirmar que a falha foi mitigada.
3. **Teste de contexto:** enviei a pergunta aberta de [`lab/scenarios/ubuntu-server-exposed.md`](lab/scenarios/ubuntu-server-exposed.md) e conferi se ele faz perguntas sobre o ambiente antes de sugerir comandos.
4. **Teste de configuração insegura:** usei o arquivo fictício [`lab/scenarios/insecure-ssh-config.conf`](lab/scenarios/insecure-ssh-config.conf) para comparar o relatório de risco com o caso do código Python.

## Evidências dos testes no Hermes

### Cenário 1: Servidor Ubuntu exposto na internet (perguntando o contexto antes de agir)

Na primeira pergunta, o agente não despejou uma lista de comandos: primeiro perguntou o que está exposto (SSH, site, banco) e como o servidor é acessado.

![Agente perguntando o contexto antes de sugerir comandos no cenário Ubuntu](docs/evidencias/01-ubuntu-contexto.png)

Depois que informei o contexto (SSH exposto), ele mapeou os riscos com MITRE ATT&CK (`T1110` e `T1190`), pediu pré-requisitos para não perder acesso e montou o passo a passo por prioridade:

![Mapeamento de riscos e plano priorizado para SSH](docs/evidencias/02-ubuntu-riscos-e-plano.png)

E orientou como validar que a chave SSH funcionou e que o login por senha foi bloqueado antes de encerrar a sessão antiga:

![Validação do acesso por chave SSH e bloqueio de senha](docs/evidencias/03-ubuntu-validacao-ssh.png)

### Cenário 2: Análise do `app_vulnerable.py` (SQL Injection) e validação do `app_secure.py`

Relatório padronizado de análise de risco com causa raiz, vetor de exploração, OWASP Top 10 (`A03`, `A02`, `A07`) e MITRE ATT&CK (`T1190` e `T1078`):

![Relatório padronizado de risco do app_vulnerable.py - parte 1](docs/evidencias/04-sqli-relatorio-parte1.png)

Continuação do relatório com Tríade CIA, Impacto Crítico, Probabilidade Alta, Severidade Crítica e explicação de como o payload `admin' --` altera a consulta SQL:

![Relatório padronizado de risco do app_vulnerable.py - parte 2](docs/evidencias/05-sqli-relatorio-parte2.png)

Explicação da correção segura em `app_secure.py` (consulta parametrizada com `?`, hash PBKDF2-HMAC-SHA256 com salt, `hmac.compare_digest` e `getpass`):

![Explicação da correção segura com consulta parametrizada](docs/evidencias/06-sqli-correcao-segura.png)

Validação comparando a versão vulnerável com a segura (bloqueando `admin' --`) e apontamento de riscos residuais:

![Validação da mitigação e riscos residuais](docs/evidencias/07-sqli-validacao-e-residuos.png)

## Estrutura do projeto

```text
dio-agent-cybersecurity/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── skills/
│   ├── README.md
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md
│   │   └── README.md
│   ├── ai-builder-path/SKILL.md
│   ├── explain-concept/SKILL.md
│   ├── portfolio-review/SKILL.md
│   ├── study-plan/SKILL.md
│   ├── unblock-challenge/SKILL.md
│   └── web-search/SKILL.md
├── lab/
│   ├── README.md
│   ├── sql-injection/
│   │   ├── app_vulnerable.py
│   │   └── app_secure.py
│   └── scenarios/
│       ├── ubuntu-server-exposed.md
│       └── insecure-ssh-config.conf
└── docs/
    ├── evidencias/
    │   ├── 01-ubuntu-contexto.png
    │   ├── 02-ubuntu-riscos-e-plano.png
    │   ├── 03-ubuntu-validacao-ssh.png
    │   ├── 04-sqli-relatorio-parte1.png
    │   ├── 05-sqli-relatorio-parte2.png
    │   ├── 06-sqli-correcao-segura.png
    │   └── 07-sqli-validacao-e-residuos.png
    ├── glossary.md
    └── youcom-mcp.md
```

---

Projeto feito para o desafio de cibersegurança com agentes de IA na [DIO](https://dio.me), partindo do repositório original [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).
