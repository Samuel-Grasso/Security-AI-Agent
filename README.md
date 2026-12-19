# 🛡️ DIO Agent — Mentor de Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como um **mentor de cibersegurança**, conduzindo análises de vulnerabilidades de forma estruturada, consultiva e defensiva — sem treinar nenhum modelo, ensinando o agente apenas por meio de arquivos Markdown.

---

## 🎯 Sobre o Projeto

Este repositório documenta a resolução do desafio prático da **DIO**, cujo objetivo é especializar o **DIO Agent** para ir além de respostas genéricas e atuar como um profissional de segurança da informação: entendendo o contexto do ambiente, avaliando impacto, probabilidade e severidade e orientando a mitigação de forma segura.

> ⚠️ **Aviso ético e de escopo:** Todos os testes e exemplos deste repositório utilizam exclusivamente código e ambientes locais de laboratório, com fins educacionais e defensivos.

---

## 📋 Progresso do Desafio

- [x] **Etapa 1:** Preparar o ambiente, clonar o repositório base (`dio-agent`) e iniciar o harness no diretório do projeto
- [x] **Etapa 2:** Criar o código vulnerável de laboratório ([`agent/app.py`](agent/app.py)) com falha de SQL Injection
- [x] **Etapa 3:** Executar a análise de AppSec via agente (identificação da falha, exploração, MITRE ATT&CK e reescrita segura)
- [x] **Etapa 4:** Aplicar a correção no `agent/app.py` e realizar nova varredura para validar a mitigação
- [x] **Etapa 5:** Criar a nova skill de análise de vulnerabilidades em [`skills/vulnerability-analysis/`](skills/vulnerability-analysis/) (`SKILL.md` e `README.md`)
- [x] **Etapa 6:** Criar o arquivo de base de conhecimento em [`agent/knowledge/security-basic.md`](agent/knowledge/security-basic.md) (conceitos de segurança, tríade CIA e boas práticas)
- [x] **Etapa 7:** Atualizar [`agent/persona.md`](agent/persona.md) e registrar a habilidade de segurança em [`AGENTS.md`](AGENTS.md)
- [x] **Etapa 8:** Validar o comportamento consultivo e defensivo do agente em cenário de laboratório (servidor Ubuntu)
- [x] **Etapa 9:** Implementar e documentar a melhoria escolhida para evolução do agente — nova skill de testes de segurança ([`skills/security-testing/`](skills/security-testing/))

---

## 🛠️ Passo a Passo Executado até o Momento

### 1️⃣ Preparação do Ambiente

1. Clonagem do repositório base oficial:
   ```bash
   git clone https://github.com/digitalinnovationone/dio-agent.git
   cd dio-agent
   ```
2. Abertura do terminal integrado do VS Code **na raiz da pasta do projeto** (onde está localizado o arquivo [`AGENTS.md`](AGENTS.md)), utilizando o harness CLI (**Antigravity CLI / `agy`**).

---

### 2️⃣ Criação do Código Vulnerável de Laboratório (`agent/app.py`)

Para testar a capacidade de análise de segurança do agente, foi criado o arquivo [`agent/app.py`](agent/app.py) simulando uma rotina de login em Python + SQLite que monta a consulta SQL concatenando diretamente a entrada do usuário via *f-string*:

```python
query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
```

Essa construção mistura instruções SQL com dados não confiáveis, criando uma vulnerabilidade clássica de **SQL Injection**.

---

### 3️⃣ Análise de Segurança (AppSec) com o Agente

No terminal dentro do projeto, foi enviado o seguinte prompt ao agente:

> *"Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta. Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o código corrigindo a falha de forma segura."*

O agente localizou e inspecionou `dio-agent/agent/app.py` e entregou o diagnóstico estruturado em quatro partes, registrado nos prints abaixo.

#### 🔍 Parte 1 — Vulnerabilidade Crítica e Falhas Secundárias (Defesa em Profundidade)

- **Vulnerabilidade principal:** **SQL Injection (SQLi)** — Severidade **Crítica** (*CWE-89 | OWASP Top 10 – Injection*) nas linhas 7–9 de [`agent/app.py`](agent/app.py).
- **Causa raiz:** Interpolação direta dos parâmetros `usuario` e `senha` na string SQL via *f-string* antes de `cursor.execute(query)`.
- **Falhas secundárias identificadas:**
  - Comparação/armazenamento de senha em texto plano (*CWE-256 / CWE-916*), sem uso de *hash* criptográfico com *salt*.
  - Gerenciamento inseguro de conexão: `conexao.close()` pode não ser executado caso ocorra uma exceção em `cursor.execute()`.
  - Consulta excessiva (`SELECT *`), retornando todas as colunas em vez de apenas o necessário para autenticação.

![Diagnóstico da vulnerabilidade crítica e falhas secundárias](docs/images/01-analise-app-vulnerabilidade.png)

---

#### ⚔️ Parte 2 — Como um Atacante Exploraria e Mapeamento no MITRE ATT&CK

- **Vetor de exploração:**
  1. **Manipulação da sintaxe SQL:** uso de metacaracteres (aspas simples, operadores booleanos e comentários SQL) para alterar a árvore sintática da consulta.
  2. **Bypass de autenticação:** reescrita lógica da cláusula `WHERE` para ser sempre verdadeira ou ignorar a checagem de senha, fazendo a função retornar `"Acesso Permitido!"` sem credenciais válidas.
  3. **Impacto ampliado:** potencial enumeração de esquema e extração não autorizada de dados do banco.
- **Mapeamento MITRE ATT&CK:**
  - **Técnica Principal:** `T1190` — *Exploit Public-Facing Application*
  - **Tática:** `TA0001` — *Initial Access*
  - **Encadeamento possível:** uso indevido de sessões/credenciais sob `T1078` — *Valid Accounts*

![Explicação da exploração e mapeamento MITRE ATT&CK](docs/images/02-analise-app-exploracao-mitre.png)

---

#### ✅ Parte 3 — Código Reescrito de Forma Segura e Melhorias Aplicadas

O agente propôs uma reescrita completa utilizando apenas a biblioteca padrão do Python, aplicando:

- **Consultas parametrizadas (`?`):** separação estrutural entre comando SQL e dados, neutralizando SQL Injection.
- **Hash com salt + comparação em tempo constante:** `hashlib.pbkdf2_hmac` (`PBKDF2-HMAC-SHA256`, 600.000 iterações + `salt` aleatório com `os.urandom(16)`) e `hmac.compare_digest` para mitigar vazamento de credenciais e *timing attacks*.
- **Fechamento seguro de recursos:** uso de `contextlib.closing` para garantir o fechamento da conexão e do cursor mesmo em caso de exceções.
- **Princípio do menor privilégio:** consulta restrita à coluna `password_hash` e resposta genérica `"Acesso Negado."` para dificultar enumeração de usuários.

![Reescrita segura do código — parte 1](docs/images/03-analise-app-codigo-seguro-parte1.png)

![Reescrita segura do código — parte 2 e resumo das melhorias](docs/images/04-analise-app-codigo-seguro-parte2.png)

---

### 4️⃣ Correção e Nova Varredura de Validação

Após atualizar [`agent/app.py`](agent/app.py) com a versão corrigida (consulta parametrizada, *hash* com *salt* e fechamento seguro da conexão), foi solicitado ao agente uma nova varredura para confirmar a mitigação:

> *"o arquivo app.py foi atualizado. Faça uma nova varredura e me confirme se a vulnerabilidade de sqlinjection foi mitigada."*

#### ✅ Confirmação da Mitigação

- **Status da SQL Injection (`CWE-89`):** **MITIGADA**
- A consulta em [`agent/app.py`](agent/app.py) passou a usar *parameterized query* (`SELECT password_hash FROM usuarios WHERE username = ?` com `(usuario,)`), eliminando qualquer interpolação ou concatenação de strings em instruções SQL.
- Credenciais e recursos protegidos com `PBKDF2-HMAC-SHA256` (*salt* aleatório de 16 bytes e 600.000 iterações), comparação em tempo constante via `hmac.compare_digest`, validação de entradas e `contextlib.closing`.

![Resultado da nova varredura confirmando mitigação de SQL Injection](docs/images/05-validacao-mitigacao-sqli.png)

#### 🔎 Achados Secundários (Não Críticos) Apontados na Varredura

Além de confirmar a eliminação do SQLi, o agente identificou três pontos de melhoria contínua (Defesa em Profundidade):

1. **Código morto / duplicado (`CWE-561` — Baixa / Qualidade):** bloco duplicado após o `return "Acesso Negado."` nas linhas 61–76 de `agent/app.py`.
2. **Tratamento de valor nulo em `verificar_senha` (Informacional):** caso `password_hash` no banco seja `NULL` (`None`), `hash_armazenado.split(...)` gera `AttributeError`; recomendação de tratar `except (ValueError, AttributeError, TypeError):`.
3. **Enumeração de usuários por tempo de resposta (`CWE-208` — Informacional):** quando o usuário não existe (`resultado is None`), o `PBKDF2` não é executado, gerando diferença de latência; recomendação de executar um *hash dummy* em ambientes expostos à rede.

![Achados secundários não críticos apontados na nova varredura](docs/images/06-validacao-achados-secundarios.png)

---

### 5️⃣ Especialização do Agente — Arquivos Criados e Alterados

Sem treinar nenhum modelo, o **DIO Agent** foi especializado em cibersegurança apenas por meio de arquivos Markdown que definem seu conhecimento, sua postura de mentoria e seu roteiro de análise defensiva:

| Arquivo | Ação | Papel na especialização |
|---------|------|-------------------------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | **Criado** | Roteiro passo a passo que o agente segue para analisar vulnerabilidades: entender o cenário, explicar o conceito, avaliar risco (**impacto**, **probabilidade** e **severidade**), mostrar como profissionais investigam, recomendar melhorias defensivas e verificar o aprendizado. Inclui regras éticas proibindo instruções ofensivas. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | **Criado** | Documentação voltada para pessoas, resumindo o objetivo e o fluxo em 5 passos da skill `vulnerability-analysis`. |
| [`agent/knowledge/security-basic.md`](agent/knowledge/security-basic.md) | **Criado** | Base de conhecimento de Fundamentos de Segurança da Informação: conceitos de **vulnerabilidade**, **ameaça** e **risco**, a tríade **CIA** (**Confidencialidade**, **Integridade** e **Disponibilidade**) e boas práticas essenciais (atualizações, autenticação forte, menor privilégio, monitoramento e backups). |
| [`agent/persona.md`](agent/persona.md) | **Alterado** | Adicionada a seção **Especialização em Segurança**, definindo que, diante de temas de segurança, o agente assume postura de mentor, explica conceitos, faz perguntas antes de responder e orienta práticas defensivas. |
| [`AGENTS.md`](AGENTS.md) | **Alterado** | Registradas as skills de segurança (`vulnerability-analysis` e `security-testing`) na tabela de Skills e na seção **Security Skills**, além da referência à base [`agent/knowledge/security-basic.md`](agent/knowledge/security-basic.md). |
| [`skills/security-testing/SKILL.md`](skills/security-testing/SKILL.md) | **Criado** | **Melhoria escolhida:** roteiro passo a passo para planejar, conduzir e avaliar testes de segurança em laboratório (validação de escopo/autorização, escolha de abordagem SAST/DAST/funcional, casos de teste, execução controlada, análise de evidências e reteste). |
| [`skills/security-testing/README.md`](skills/security-testing/README.md) | **Criado** | Documentação humana da skill `security-testing`, detalhando objetivo e fluxo em 6 passos. |

---

### 6️⃣ Conversa e Validação do Agente em Cenário de Laboratório (Servidor Ubuntu)

Com os arquivos criados e configurados, o agente foi testado em um cenário de servidor Ubuntu de laboratório exposto na internet.

#### 🧪 Teste 1 — Primeiro contato com o cenário aberto

Prompt enviado ao agente:

> *"Quero analisar uma vulnerabilidade. Tenho um servidor Ubuntu exposto na internet e não sei por onde começar."*

O agente propôs uma visão estruturada de fora para dentro (superfície de ataque → sistema operacional → serviços/aplicações → logs), citando verificações de superfície (`ss -tulnp` e `ufw status verbose`), e encerrou fazendo perguntas de contexto antes de aprofundar o diagnóstico (o que roda no servidor e se já existe alguma CVE/serviço/alerta específico).

![Início da análise do cenário de servidor Ubuntu exposto na internet](docs/images/07-teste-agente-cenario-ubuntu-parte1.png)

![Perguntas de contexto feitas pelo agente para aprofundar a análise](docs/images/08-teste-agente-perguntas-contexto.png)

#### 🧭 Teste 2 — Condução como mentor defensivo (raciocínio antes da ação)

Na sequência, foi fornecido o contexto completo do servidor de laboratório pedindo que o agente atuasse como mentor, sem presumir vulnerabilidades nem executar ações:

> *"É um servidor meu, de laboratório, usado para hospedar um site de testes. Tenho acesso administrador por SSH. Não recebi alertas nem observei comportamento estranho; Quero fazer uma avaliação inicial. Sou iniciante em Segurança. Com essas informações, me guie como mentor: Diga o que já sabemos, o que ainda precisamos descobrir e quais seriam as três primeiras verificações defensivas. Explique o motivo de cada uma em lista simples. Não presuma que existam vulnerabilidades e não execute nenhuma ação. Quero entender o raciocinio primeiro."*

O agente respondeu seguindo a postura de mentor defensivo:
- **Organizou o que já se sabe** (ambiente próprio de laboratório autorizado, exposição na internet, finalidade de site de testes, acesso via SSH e ausência de alertas ou anomalias).
- **Estruturou as três primeiras verificações defensivas** explicando o motivo de cada uma sem executar comandos nem presumir falhas:
  1. **Mapear portas, serviços ativos e regras de firewall** — confirmar que apenas o necessário está exposto;
  2. **Conferir versão do Ubuntu, serviços do site e status das atualizações** — estabelecer a base de higiene de segurança sem achismos;
  3. **Revisar a configuração do acesso administrativo via SSH** — validar autenticação (chaves vs. senha), acesso `root` e limitação de entrada.
- **Sintetizou o raciocínio profissional** (`inventário → manutenção → controle de acesso`) e propôs explorar **uma verificação por vez**, respeitando o ritmo de aprendizado.

![Agente organizando o raciocínio e o contexto conhecido do servidor de laboratório](docs/images/09-teste-mentor-raciocinio-contexto.png)

![Três primeiras verificações defensivas e síntese do raciocínio de segurança](docs/images/10-teste-mentor-tres-verificacoes.png)

---

### 7️⃣ Melhoria Escolhida — Skill de Testes de Segurança (`security-testing`)

Como evolução além do roteiro base do desafio, foi criada uma segunda skill defensiva seguindo uma das sugestões da Expert: **[`skills/security-testing/`](skills/security-testing/)** (`SKILL.md` + `README.md`), registrada na tabela oficial de skills em [`AGENTS.md`](AGENTS.md).

#### Por que essa melhoria?
Enquanto `vulnerability-analysis` ensina o estudante a **diagnosticar e classificar** vulnerabilidades, a `security-testing` fecha o ciclo de AppSec/DevSecOps ensinando a **planejar testes, validar controles de segurança e confirmar correções (reteste)** com método e rigor ético:

1. **Validação obrigatória de escopo e autorização** antes de qualquer passo prático;
2. **Escolha didática da abordagem** (SAST, testes funcionais/automatizados, DAST em laboratório ou revisão de configuração/dependências);
3. **Planejamento orientado a hipóteses** (controle avaliado, comportamento esperado, cenário de validação não destrutivo e critério de aprovação/falha);
4. **Execução controlada e incremental** — um teste por vez, explicando o raciocínio antes de comandos;
5. **Classificação de evidências** (*Aprovado*, *Falhou* ou *Inconclusivo*) com avaliação de **impacto**, **probabilidade** e **severidade**;
6. **Registro padronizado e verificação do aprendizado** fechando o ciclo *testar → corrigir → retestar → documentar*.

---

## 🚀 Como Rodar o Agente no Harness

O **DIO Agent** segue o padrão [`AGENTS.md`](AGENTS.md) e pode ser executado em diferentes harnesses compatíveis (como **Google Antigravity / `agy`**, **Hermes**, **Claude Code**, **Codex** ou **OpenCode**).

1. Abra o terminal **dentro da pasta raiz do projeto** (`dio-agent/`, onde está o arquivo `AGENTS.md`).
   > 💡 **Atenção:** se o harness for aberto fora da pasta do projeto, ele não carregará `AGENTS.md`, `agent/persona.md`, `agent/knowledge/` nem `skills/`.
2. Inicie o harness escolhido (ex.: `agy` ou `hermes`).
3. Envie seu prompt ou descreva o cenário de segurança para o agente.

---

## 🗂️ Estrutura Atual do Repositório

```text
dio-agent/
├── README.md                          Documentação da evolução do projeto
├── AGENTS.md                          Definição principal do agente (lida pelo harness)
├── CLAUDE.md                          Atalho de compatibilidade para Claude Code
├── agent/
│   ├── app.py                         Código de laboratório corrigido (consulta parametrizada + PBKDF2)
│   ├── persona.md                     Personalidade, tom de voz e especialização em segurança
│   └── knowledge/                     Base de conhecimento do agente
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basic.md          Fundamentos de segurança, tríade CIA e boas práticas
├── skills/                            Habilidades do agente (uma pasta por skill com SKILL.md)
│   ├── README.md
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── security-testing/              Skill de testes de segurança defensivos (melhoria escolhida)
│   │   ├── README.md
│   │   └── SKILL.md
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── vulnerability-analysis/        Skill de análise defensiva de vulnerabilidades
│   │   ├── README.md
│   │   └── SKILL.md
│   └── web-search/
└── docs/
    ├── glossary.md                    Glossário de termos (Agente, Harness, Skill)
    ├── youcom-mcp.md                  Integração opcional de busca via You.com
    └── images/                        Evidências (prints) das etapas executadas
        ├── 01-analise-app-vulnerabilidade.png
        ├── 02-analise-app-exploracao-mitre.png
        ├── 03-analise-app-codigo-seguro-parte1.png
        ├── 04-analise-app-codigo-seguro-parte2.png
        ├── 05-validacao-mitigacao-sqli.png
        ├── 06-validacao-achados-secundarios.png
        ├── 07-teste-agente-cenario-ubuntu-parte1.png
        ├── 08-teste-agente-perguntas-contexto.png
        ├── 09-teste-mentor-raciocinio-contexto.png
        └── 10-teste-mentor-tres-verificacoes.png
```

---

## ✅ Checklist Final antes da Publicação

- [x] Novas skills possuem `SKILL.md` com `name` e `description` e aparecem na tabela do [`AGENTS.md`](AGENTS.md);
- [x] Todos os testes e exemplos utilizam apenas código e ambientes de laboratório;
- [x] Todo arquivo e pasta citados neste `README.md` existem e possuem conteúdo;
- [ ] Publicar o repositório atualizado em uma conta pública no GitHub (nome legível, em minúsculas e sem acento) e enviar o link do repositório.

---

## 📚 Referências

- Repositório base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent)
- [MITRE ATT&CK — T1190 (Exploit Public-Facing Application)](https://attack.mitre.org/techniques/T1190/)
- [OWASP Top 10 — Injection / CWE-89](https://owasp.org/www-community/attacks/SQL_Injection)
