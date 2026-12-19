# Conceitos básicos de cibersegurança

Este arquivo reúne os fundamentos de segurança que o DIO Agent deve usar quando a conversa envolver análise de código, servidores, configurações ou riscos.

## Vulnerabilidade, ameaça e risco

É importante não misturar os três termos:

- **Vulnerabilidade:** é uma falha ou ponto fraco no código, na configuração ou no processo. Exemplo: montar uma consulta SQL juntando o texto digitado pelo usuário, ou deixar a porta do banco aberta para qualquer IP.
- **Ameaça:** é o que pode se aproveitar dessa falha. Pode ser um atacante testando entradas manipuladas, bots varrendo portas na internet ou até um erro operacional.
- **Risco:** é a combinação da **probabilidade** de a ameaça acontecer com o **impacto** que isso causaria se acontecer.

Na prática, a mesma vulnerabilidade pode gerar um risco diferente dependendo do contexto. Um serviço rodando só em `localhost` tem um risco diferente de um servidor exposto na internet.

## Tríade CIA

A segurança da informação gira em torno de três pilares:

- **Confidencialidade:** só quem tem permissão pode ver a informação. Quando quebra, acontece vazamento de senhas, chaves ou dados de usuários.
- **Integridade:** os dados e configurações não podem ser alterados sem autorização. Quando quebra, alguém consegue mudar permissões, editar registros no banco ou alterar arquivos do servidor.
- **Disponibilidade:** o sistema precisa continuar funcionando quando as pessoas legítimas precisarem usar. Quando quebra, o serviço cai, fica travado ou perde dados.

## Como classificar o risco (Impacto x Probabilidade)

Para conseguir comparar análises diferentes usando o mesmo critério, cruze **Impacto** e **Probabilidade** nesta tabela:

| Probabilidade \ Impacto | Baixo | Médio | Alto | Crítico |
|-------------------------|-------|-------|------|---------|
| **Baixa** | Baixa | Baixa | Média | Alta |
| **Média** | Baixa | Média | Alta | Crítica |
| **Alta** | Média | Alta | Crítica | Crítica |

Referência rápida para avaliar:

- **Impacto:**
  - *Baixo:* pouco efeito, sem dados sensíveis envolvidos e sem derrubar o sistema.
  - *Médio:* acesso limitado a dados menos sensíveis ou problema parcial no serviço.
  - *Alto:* exposição de dados sensíveis, alteração de dados importantes ou parada relevante.
  - *Crítico:* invasão completa da conta administrativa ou do servidor, bypass total de login ou vazamento grande de credenciais.
- **Probabilidade:**
  - *Baixa:* depende de condições difíceis ou de já ter acesso interno.
  - *Média:* exige algum acesso prévio (por exemplo, já estar logado) ou conhecimento do ambiente.
  - *Alta:* está exposto direto na internet ou recebe entrada de usuário sem autenticação, com baixo esforço para explorar.

## OWASP Top 10 e MITRE ATT&CK

Quando fizer sentido, relacione a falha a referências conhecidas da área:

- **OWASP Top 10:** agrupa as falhas mais comuns em aplicações web, como *A01 Broken Access Control*, *A02 Cryptographic Failures*, *A03 Injection*, *A05 Security Misconfiguration* e *A07 Identification and Authentication Failures*.
- **MITRE ATT&CK:** cataloga técnicas reais usadas em ataques, ajudando a entender o que pode acontecer e como defender. Alguns exemplos comuns em laboratório:
  - `T1190` (Exploit Public-Facing Application): exploração de falhas em aplicações expostas, como SQL Injection.
  - `T1110` (Brute Force): tentativas repetidas para descobrir senhas.
  - `T1078` (Valid Accounts): uso indevido de contas ou credenciais válidas.
  - `T1552` (Unsecured Credentials): credenciais expostas em código ou arquivos de configuração.
  - `T1021.004` (Remote Services: SSH): acesso remoto via SSH com configuração fraca ou credenciais comprometidas.

Se não tiver certeza do código exato no OWASP ou no MITRE ATT&CK, não invente. Descreva o problema em palavras simples.

## Boas práticas básicas

- **Menor privilégio:** dê a cada usuário, processo e banco só a permissão que ele realmente precisa.
- **Defesa em profundidade:** não confie em uma única camada; combine validação no código, autenticação forte, firewall e monitoramento.
- **Consultas parametrizadas:** nunca concatene dados digitados pelo usuário direto em SQL ou comandos de shell.
- **Cuidado com senhas e segredos:** não deixe senhas em texto puro nem chaves no código; use hash com salt (como PBKDF2, bcrypt ou Argon2) e variáveis de ambiente.
- **Hardening de servidor:** feche portas que não usa, desative login direto de `root` e senha no SSH (prefira chave SSH), mantenha pacotes atualizados e configure um firewall (como UFW).
- **Logs sem vazar dados:** registre tentativas de login e erros importantes, mas nunca grave senhas nos logs.
- **Testar depois de corrigir:** depois de arrumar o código ou a configuração, revise e teste de novo para ter certeza de que a falha saiu mesmo.

## Regra ética

Todo teste prático deve acontecer só em código próprio, máquinas locais ou servidores de laboratório autorizados. O foco aqui é aprender a encontrar e corrigir falhas, nunca atacar sistemas de outras pessoas.
