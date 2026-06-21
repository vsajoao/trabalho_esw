---
title: Projeto Fisico de Banco de Dados
status: validado
tags:
  - banco-de-dados
  - projeto-fisico
  - sqlite
---

# Projeto Fisico de Banco de Dados

## 1. Objetivo e Escopo

Este documento apresenta o projeto fisico do banco de dados do Sistema Kanban para o Prototipo 1.0. A estrutura persiste usuarios, participacoes em projetos, quadros, raias, colunas, cartoes e eventos de movimentacao necessarios ao controle de acesso e ao calculo das metricas de fluxo.

O modelo responde aos requisitos definidos em [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]] e as funcionalidades descritas em [[04-Historias-de-Usuario/Historias-de-Usuario|Historias de Usuario]]. Projetos sao armazenados para representar a participacao dos usuarios, mas o modelo nao acrescenta servicos de criacao, atualizacao ou exclusao de projetos ao escopo do prototipo.

## 2. Decisoes de Projeto

- **SGBD:** SQLite, por dispensar um servico separado e facilitar a demonstracao academica local.
- **Integridade referencial:** a conexao deve executar `PRAGMA foreign_keys = ON` antes de manipular os dados.
- **Identificadores internos:** inteiros gerados por `INTEGER PRIMARY KEY`, sem uso de `AUTOINCREMENT`.
- **Datas e instantes:** valores `TEXT` em ISO 8601; instantes sao registrados em UTC e datas sem horario usam `AAAA-MM-DD`.
- **Senhas:** somente o hash produzido pelo mecanismo de autenticacao e armazenado; senhas em texto simples nao integram o modelo.
- **Metricas:** cycle time, lead time, throughput e work-in-progress sao calculados sob demanda, sem tabelas de valores derivados.
- **Exclusao:** a exclusao e fisica. Quadros e cartoes removem seus dados dependentes; raias e colunas ocupadas nao podem ser excluidas diretamente.
- **Limite WIP:** `NULL` representa limite ainda nao configurado. Quando informado, o valor deve ser inteiro maior ou igual a zero. A verificacao gera aviso na aplicacao, sem bloquear a movimentacao.

> [!note] Limite da decisao tecnologica
> A escolha do SQLite passa a orientar o futuro Architecture Notebook e a implementacao. Linguagem e framework da aplicacao permanecem a definir.

## 3. Diagrama Fisico

![Diagrama fisico do banco de dados do Sistema Kanban](Diagrama-Fisico-Banco-de-Dados.svg)

**Legenda:** `PK` indica chave primaria, `FK` chave estrangeira, `UK` restricao de unicidade, `NN` valor obrigatorio e `CK` restricao de dominio. A notacao `1:N` indica um registro de origem relacionado a varios registros de destino.

## 4. Catalogo de Tabelas

### 4.1 usuarios

**Proposito:** armazenar as contas usadas no cadastro, na autenticacao, na participacao em projetos e na atribuicao de responsabilidade pelos cartoes.

| Coluna | Tipo SQLite | Chave ou restricao | Descricao |
| --- | --- | --- | --- |
| `id` | `INTEGER` | PK | Identificador interno do usuario. |
| `nome` | `TEXT` | NN | Nome apresentado no sistema. |
| `email` | `TEXT COLLATE NOCASE` | NN, UK | E-mail usado como credencial, unico sem diferenciar maiusculas de minusculas. |
| `senha_hash` | `TEXT` | NN | Hash da senha produzido pelo mecanismo de autenticacao. |
| `criado_em` | `TEXT` | NN, padrao `CURRENT_TIMESTAMP` | Instante de criacao da conta em UTC. |

### 4.2 projetos

**Proposito:** identificar os projetos dos quais os usuarios participam e aos quais os quadros pertencem.

| Coluna | Tipo SQLite | Chave ou restricao | Descricao |
| --- | --- | --- | --- |
| `id` | `INTEGER` | PK | Identificador interno do projeto. |
| `nome` | `TEXT` | NN | Nome apresentado na selecao de projetos. |
| `descricao` | `TEXT` | Opcional | Descricao breve do projeto. |
| `criado_em` | `TEXT` | NN, padrao `CURRENT_TIMESTAMP` | Instante de criacao do registro em UTC. |

Os projetos utilizados na demonstracao podem ser previamente cadastrados. Isso nao cria um servico de gerenciamento de projetos na interface.

### 4.3 usuarios_projetos

**Proposito:** representar a participacao de usuarios em projetos e sustentar a restricao de acesso somente aos projetos dos quais cada usuario participa.

| Coluna | Tipo SQLite | Chave ou restricao | Descricao |
| --- | --- | --- | --- |
| `usuario_id` | `INTEGER` | PK composta, FK, NN | Usuario participante; referencia `usuarios.id`. |
| `projeto_id` | `INTEGER` | PK composta, FK, NN | Projeto acessivel; referencia `projetos.id`. |
| `associado_em` | `TEXT` | NN, padrao `CURRENT_TIMESTAMP` | Instante de registro da participacao em UTC. |

A chave primaria composta (`usuario_id`, `projeto_id`) impede participacoes duplicadas. Nao foi incluido um campo de papel porque o enunciado nao define perfis de autorizacao persistentes.

### 4.4 quadros

**Proposito:** armazenar os quadros Kanban pertencentes a cada projeto.

| Coluna | Tipo SQLite | Chave ou restricao | Descricao |
| --- | --- | --- | --- |
| `id` | `INTEGER` | PK | Identificador interno do quadro. |
| `projeto_id` | `INTEGER` | FK, NN | Projeto proprietario; referencia `projetos.id`. |
| `nome` | `TEXT` | NN | Nome do quadro. |
| `descricao` | `TEXT` | Opcional | Descricao do quadro. |
| `criado_em` | `TEXT` | NN, padrao `CURRENT_TIMESTAMP` | Instante de criacao em UTC. |
| `atualizado_em` | `TEXT` | NN, padrao `CURRENT_TIMESTAMP` | Instante da ultima alteracao, atualizado pela aplicacao. |

A criacao de um quadro e das colunas obrigatorias `A Fazer`, `Fazendo` e `Feito` deve ocorrer na mesma transacao.

### 4.5 raias

**Proposito:** organizar grupos ou fluxos de trabalho dentro de um quadro.

| Coluna | Tipo SQLite | Chave ou restricao | Descricao |
| --- | --- | --- | --- |
| `id` | `INTEGER` | PK | Identificador interno da raia. |
| `quadro_id` | `INTEGER` | FK, NN | Quadro ao qual a raia pertence; referencia `quadros.id`. |
| `nome` | `TEXT` | NN | Nome apresentado no quadro. |
| `ordem` | `INTEGER` | NN, UK composta, CK `>= 0` | Posicao da raia no quadro. |
| `criado_em` | `TEXT` | NN, padrao `CURRENT_TIMESTAMP` | Instante de criacao em UTC. |

A combinacao (`quadro_id`, `ordem`) e unica. A combinacao tecnica (`quadro_id`, `id`) tambem e declarada unica para permitir que as chaves compostas de `cartoes` e `historico_cartoes` garantam o mesmo quadro.

### 4.6 colunas

**Proposito:** armazenar as etapas obrigatorias do fluxo Kanban e o limite WIP configurado em cada etapa.

| Coluna | Tipo SQLite | Chave ou restricao | Descricao |
| --- | --- | --- | --- |
| `id` | `INTEGER` | PK | Identificador interno da coluna. |
| `quadro_id` | `INTEGER` | FK, NN | Quadro ao qual a coluna pertence; referencia `quadros.id`. |
| `nome` | `TEXT` | NN, UK composta, CK | Um dos valores `A Fazer`, `Fazendo` ou `Feito`. |
| `ordem` | `INTEGER` | NN, UK composta, CK `>= 0` | Posicao da coluna no quadro. |
| `limite_wip` | `INTEGER` | Opcional, CK `>= 0` | Limite configurado; `NULL` indica que ainda nao foi definido. |
| `criado_em` | `TEXT` | NN, padrao `CURRENT_TIMESTAMP` | Instante de criacao em UTC. |

As combinacoes (`quadro_id`, `nome`) e (`quadro_id`, `ordem`) sao unicas. A combinacao tecnica (`quadro_id`, `id`) sustenta as chaves estrangeiras compostas das tabelas dependentes.

### 4.7 cartoes

**Proposito:** armazenar as atividades e sua posicao atual no quadro.

| Coluna | Tipo SQLite | Chave ou restricao | Descricao |
| --- | --- | --- | --- |
| `id` | `INTEGER` | PK | Identificador interno do registro. |
| `quadro_id` | `INTEGER` | FK, NN | Quadro ao qual o cartao pertence; referencia `quadros.id`. |
| `identificador` | `TEXT` | NN, UK composta | Identificador visivel, unico dentro do quadro, como `KAN-20`. |
| `nome` | `TEXT` | NN | Nome da atividade. |
| `responsavel_id` | `INTEGER` | FK, NN | Usuario responsavel; referencia `usuarios.id`. |
| `data_limite` | `TEXT` | NN, CK de data ISO 8601 | Data limite no formato `AAAA-MM-DD`. |
| `prioridade` | `TEXT` | NN, CK | Valor `baixa`, `media` ou `alta`. |
| `descricao` | `TEXT` | NN | Descricao da atividade. |
| `raia_id` | `INTEGER` | FK composta, NN | Raia atual do cartao no mesmo quadro. |
| `coluna_id` | `INTEGER` | FK composta, NN | Coluna atual do cartao no mesmo quadro. |
| `criado_em` | `TEXT` | NN, padrao `CURRENT_TIMESTAMP` | Instante usado como inicio do lead time. |
| `atualizado_em` | `TEXT` | NN, padrao `CURRENT_TIMESTAMP` | Instante da ultima alteracao, atualizado pela aplicacao. |

A combinacao (`quadro_id`, `identificador`) e unica. As chaves (`quadro_id`, `raia_id`) e (`quadro_id`, `coluna_id`) referenciam as combinacoes correspondentes em `raias` e `colunas`, impedindo posicoes pertencentes a outro quadro. A combinacao tecnica (`quadro_id`, `id`) permite aplicar a mesma garantia ao historico.

### 4.8 historico_cartoes

**Proposito:** registrar a posicao inicial e cada movimentacao do cartao para preservar a rastreabilidade e fornecer os dados das metricas de fluxo.

| Coluna | Tipo SQLite | Chave ou restricao | Descricao |
| --- | --- | --- | --- |
| `id` | `INTEGER` | PK | Identificador interno do evento. |
| `quadro_id` | `INTEGER` | FK composta, NN | Quadro do cartao no momento do evento. |
| `cartao_id` | `INTEGER` | FK composta, NN | Cartao relacionado no mesmo quadro. |
| `tipo_evento` | `TEXT` | NN, CK | Valor `criacao` ou `movimentacao`. |
| `raia_origem_id` | `INTEGER` | FK composta, opcional | Raia anterior; nula somente no evento de criacao. |
| `coluna_origem_id` | `INTEGER` | FK composta, opcional | Coluna anterior; nula somente no evento de criacao. |
| `raia_destino_id` | `INTEGER` | FK composta, NN | Raia ocupada depois do evento. |
| `coluna_destino_id` | `INTEGER` | FK composta, NN | Coluna ocupada depois do evento. |
| `usuario_id` | `INTEGER` | FK, NN | Usuario autenticado que realizou a operacao. |
| `ocorrido_em` | `TEXT` | NN, padrao `CURRENT_TIMESTAMP` | Instante do evento em UTC. |

No evento `criacao`, os campos de origem devem ser nulos. No evento `movimentacao`, as quatro referencias de origem e destino devem ser informadas. A criacao ou movimentacao deve atualizar `cartoes` e inserir o evento correspondente na mesma transacao.

## 5. Relacionamentos e Cardinalidades

| Origem | Cardinalidade | Destino | Implementacao |
| --- | --- | --- | --- |
| `usuarios` | N:N | `projetos` | Resolvida por `usuarios_projetos`, cuja PK e (`usuario_id`, `projeto_id`). |
| `projetos` | 1:N | `quadros` | `quadros.projeto_id` referencia `projetos.id`. |
| `quadros` | 1:N | `raias` | `raias.quadro_id` referencia `quadros.id`. |
| `quadros` | 1:N | `colunas` | `colunas.quadro_id` referencia `quadros.id`. |
| `quadros` | 1:N | `cartoes` | `cartoes.quadro_id` referencia `quadros.id`. |
| `usuarios` | 1:N | `cartoes` | `cartoes.responsavel_id` referencia `usuarios.id`. |
| `raias` | 1:N | `cartoes` | A FK composta mantem raia e cartao no mesmo quadro. |
| `colunas` | 1:N | `cartoes` | A FK composta mantem coluna e cartao no mesmo quadro. |
| `cartoes` | 1:N | `historico_cartoes` | A FK composta mantem evento e cartao no mesmo quadro. |
| `usuarios` | 1:N | `historico_cartoes` | `historico_cartoes.usuario_id` identifica o executor. |

As referencias de origem e destino do historico repetem os relacionamentos com `raias` e `colunas`. Elas permitem reconstruir a movimentacao sem depender apenas da posicao atual do cartao.

## 6. Integridade, Exclusao e Transacoes

- Exclusao de quadro remove em cascata suas raias, colunas, cartoes e historicos.
- Exclusao de cartao remove em cascata seus eventos de historico.
- Exclusao direta de raia ou coluna referenciada por um cartao ou evento e rejeitada.
- Exclusao de usuario ou projeto referenciado e rejeitada, pois esses servicos nao integram o escopo do Prototipo 1.0.
- As FKs compostas de posicao devem ser `DEFERRABLE INITIALLY DEFERRED`, permitindo validar a consistencia ao final de cada transacao.
- Cadastro de quadro, criacao de cartao, movimentacao e exclusoes compostas devem ser atomicos. Uma falha deve desfazer toda a operacao.
- O responsavel pelo cartao deve participar do projeto. Como essa validacao envolve tabelas diferentes, ela deve ser verificada pela camada de negocio dentro da transacao.
- O aviso de limite WIP tambem pertence a regra de negocio: o banco persiste o limite e a posicao, mas nao bloqueia uma movimentacao que atinja ou ultrapasse o valor.

## 7. Indices

As PKs e restricoes `UNIQUE` criam indices automaticamente no SQLite. Alem deles, o projeto preve:

| Indice | Colunas | Finalidade |
| --- | --- | --- |
| `idx_usuarios_projetos_projeto` | `projeto_id, usuario_id` | Listar participantes e verificar acesso pelo projeto. |
| `idx_quadros_projeto` | `projeto_id` | Listar os quadros do projeto selecionado. |
| `idx_cartoes_posicao` | `quadro_id, coluna_id, raia_id` | Carregar o quadro e calcular o WIP atual. |
| `idx_cartoes_responsavel` | `responsavel_id` | Localizar atividades atribuidas a um usuario. |
| `idx_historico_cartao_tempo` | `cartao_id, ocorrido_em` | Encontrar as primeiras entradas para cycle time e lead time. |
| `idx_historico_destino_tempo` | `quadro_id, coluna_destino_id, ocorrido_em` | Consultar entradas em colunas por quadro e periodo. |

## 8. Suporte as Metricas

| Metrica | Dados utilizados | Regra de obtencao |
| --- | --- | --- |
| Cycle time | `historico_cartoes` e `colunas` | Diferenca entre a primeira entrada do cartao em `Fazendo` e a primeira entrada em `Feito`. |
| Lead time | `cartoes.criado_em`, `historico_cartoes` e `colunas` | Diferenca entre a criacao e a primeira entrada em `Feito`. |
| Throughput | `historico_cartoes` e `colunas` | Contagem de cartoes distintos cuja primeira entrada em `Feito` ocorreu no periodo consultado. |
| Work-in-progress | `cartoes` e `colunas` | Contagem atual de cartoes associados a coluna `Fazendo` do quadro. |

O evento inicial garante que um cartao criado diretamente em `Fazendo` ou `Feito` possua uma entrada registrada. Se nao existirem os eventos exigidos para uma metrica temporal, o resultado deve ser apresentado como `Sem dados suficientes`.

## 9. Atendimento a Rubrica

| Criterio | Evidencia |
| --- | --- |
| Projeto fisico composto por diagrama e texto | Secao 3 apresenta o diagrama e as secoes 4 a 8 descrevem o modelo. |
| Diagrama identifica tabelas e relacionamentos | O SVG apresenta as oito tabelas, suas chaves e as ligacoes com cardinalidades. |
| Nome, colunas, chaves e relacionamentos informados por tabela | A Secao 4 contem o catalogo completo e a Secao 5 consolida as cardinalidades. |
| Proposito de cada tabela descrito | Cada subseção do catalogo inicia com o proposito da respectiva tabela. |
