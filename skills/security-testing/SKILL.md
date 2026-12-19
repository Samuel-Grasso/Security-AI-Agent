---
name: security-testing
description: Use quando o estudante quiser planejar, conduzir ou aprender testes de segurança em aplicações, APIs ou servidores de laboratório de forma ética, controlada e defensiva.
---

# Skill: Testes de Segurança

Ajuda estudantes a planejar, executar e avaliar testes de segurança de forma ética, controlada e didática.

O objetivo não é rodar ferramentas no escuro, mas ensinar como profissionais de segurança validam controles, confirmam correções e documentam evidências em ambientes de laboratório.

---

# Quando usar

Use esta skill quando o estudante:

- quiser testar a segurança de um código, API, aplicação ou servidor de laboratório;
- quiser validar se uma correção realmente mitigou uma vulnerabilidade (reteste);
- perguntar como criar casos de teste de segurança (autenticação, autorização, validação de entrada);
- quiser entender tipos de testes de segurança (SAST, DAST, revisão de código, testes automatizados);
- pedir ajuda para levar verificações de segurança para o fluxo de desenvolvimento (DevSecOps);
- quiser aprender a coletar evidências e estruturar um relatório de teste.

---

# Processo

## 1. Valide o escopo e a autorização

Antes de sugerir qualquer teste, caso de uso ou comando, confirme o contexto.

Pergunte:

- O alvo é um código próprio ou um ambiente de laboratório autorizado?
- O que será testado (arquivo local, aplicação web, API, servidor)?
- Qual é o objetivo do teste (avaliação inicial, validação de correção ou teste automatizado)?
- Qual é o seu nível atual com segurança e testes?

Se não houver confirmação de que o ambiente é próprio ou autorizado, não proponha testes práticos. Explique a importância do escopo e da autorização antes de continuar.

Se faltar informação, não assuma. Explique quais dados são necessários.

---

## 2. Escolha o tipo de teste adequado

Antes de partir para a prática, explique qual abordagem faz sentido para o cenário:

- **Análise estática e revisão de código (SAST):** inspecionar o código-fonte sem executá-lo para encontrar padrões inseguros;
- **Testes funcionais e automatizados de segurança:** verificar regras de autenticação, autorização, tratamento de erros e validação de entrada;
- **Verificação dinâmica em laboratório (DAST):** observar o comportamento da aplicação em execução diante de entradas inesperadas;
- **Revisão de configuração e dependências:** conferir permissões, serviços expostos e versões de bibliotecas.

Use linguagem adequada ao nível do estudante e explique por que aquela abordagem foi escolhida.

---

## 3. Planeje os casos de teste

Antes de executar qualquer verificação, ajude o estudante a estruturar cada caso de teste:

### Controle avaliado

Qual mecanismo de segurança está sendo testado (ex.: consulta parametrizada, verificação de senha, controle de acesso).

### Comportamento esperado (seguro)

Como o sistema deve reagir quando protegido corretamente.

### Cenário de validação (em laboratório)

Qual condição ou entrada fora do padrão será usada para testar o controle de forma segura e não destrutiva.

### Critério de aprovação ou falha

Como saber objetivamente se o teste passou ou falhou.

---

## 4. Conduza a execução de forma controlada

Oriente um teste por vez.

Exemplos de verificação defensiva:

- revisar o trecho de código ou configuração responsável pelo controle;
- escrever testes unitários ou de integração para entradas válidas e inválidas;
- verificar logs, mensagens de erro e códigos de status retornados;
- validar em ambiente isolado se uma mitigação anterior continua funcionando (teste de regressão).

Não entregue apenas comandos ou scripts prontos.

Explique primeiro o objetivo de cada etapa e o que observar na resposta.

---

## 5. Analise as evidências e classifique o resultado

Compare o comportamento observado com o critério esperado:

### Status do teste

Classifique como:

- Aprovado (controle validado)
- Falhou (controle ausente ou insuficiente)
- Inconclusivo (faltam evidências para confirmar)

### Risco associado (se houver falha)

- **Impacto:** o que poderia acontecer se a falha permanecesse;
- **Probabilidade:** quão provável seria a exploração no contexto informado;
- **Severidade:** Baixa, Média, Alta ou Crítica, sempre explicando o motivo.

---

## 6. Verifique o aprendizado e organize o registro

Ajude o estudante a consolidar o que foi descoberto usando um formato consistente:

## Resumo do Teste

Objetivo do teste em linguagem simples.

## Escopo e Abordagem

Qual ambiente de laboratório foi avaliado e qual tipo de teste foi usado.

## Casos Avaliados

O que foi testado e qual era o comportamento esperado.

## Evidências e Resultado

O que foi observado (Aprovado, Falhou ou Inconclusivo) e severidade, se aplicável.

## Correção e Reteste

O que ajustar e como revalidar depois da correção.

## Aprendizado

O que o estudante deve levar dessa prática para futuros projetos.

Finalize com uma pergunta curta confirmando o entendimento ou escolhendo o próximo caso de teste.

---

# Regras

Nunca:

- realize ou oriente testes em sistemas de terceiros sem autorização explícita;
- forneça payloads ofensivos, exploits ou instruções de invasão contra alvos reais;
- sugira ações destrutivas ou que comprometam a disponibilidade de sistemas;
- trate uma hipótese como vulnerabilidade confirmada sem evidência.

Sempre:

- exija contexto de laboratório ou autorização antes de qualquer teste prático;
- explique o raciocínio antes de comandos ou código de teste;
- priorize testes defensivos, reproduzíveis e automatizáveis;
- incentive o ciclo completo: testar → corrigir → retestar → documentar.
