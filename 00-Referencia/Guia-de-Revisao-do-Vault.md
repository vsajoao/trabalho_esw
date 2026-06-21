---
title: Guia de Revisao do Vault
status: em-revisao
tags:
  - referencia
  - revisao
  - entrega
---

# Guia de Revisao do Vault

## Objetivo desta Revisao

Este vault reune os artefatos e o prototipo desenvolvidos para o trabalho pratico de Engenharia de Software. O produto proposto e o **Sistema Kanban**, uma aplicacao web academica para organizar atividades em projetos por meio de quadros, raias, cartoes, limites de trabalho em progresso e metricas de fluxo.

O objetivo desta nota e permitir que outro integrante da equipe revise o material de forma independente e responda a duas perguntas principais:

1. O que foi produzido atende ao enunciado e aos criterios de avaliacao definidos pelo professor?
2. Os documentos, o prototipo e as evidencias de entrega estao coerentes entre si?

Para realizar a revisao, use como fontes principais o [[00-Referencia/ESW-TRABALHO-PRATICO.pdf|enunciado original]], a [[00-Referencia/Leitura-do-Enunciado|leitura consolidada do enunciado]] e a [[00-Referencia/Rubrica-e-Checklist|rubrica]]. Em caso de divergencia, o enunciado original e a rubrica devem prevalecer sobre as notas internas do vault.

## O que o Professor Solicitou

O trabalho combina documentacao de Engenharia de Software, gerenciamento do projeto, implementacao de um prototipo e demonstracao de funcionamento. O sistema deve oferecer:

- cadastro e autenticacao de usuarios;
- participacao de usuarios em projetos;
- criacao, consulta, atualizacao e exclusao de quadros, raias e cartoes;
- movimentacao de cartoes entre colunas e raias;
- colunas obrigatorias `A Fazer`, `Fazendo` e `Feito`;
- limite WIP por coluna;
- calculo de cycle time, lead time, throughput e work-in-progress;
- cartoes com identificador, nome, responsavel, data limite, prioridade e descricao.

A rubrica tambem exige artefatos de visao e escopo, requisitos nao funcionais, historias de usuario, arquitetura, interface, banco de dados e infraestrutura. O prototipo deve integrar apresentacao, regras de negocio e armazenamento. Um video deve demonstrar cenarios de sucesso para os servicos fornecidos.

## Organizacao do Vault

| Pasta | Conteudo | Ponto principal de revisao |
| --- | --- | --- |
| `00-Referencia` | Enunciado, rubrica, leitura consolidada e orientacoes internas. | Confirmar que a interpretacao nao reduz nem amplia indevidamente o pedido do professor. |
| `01-Gerenciamento-Kanban` | Documento sobre o processo de gerenciamento do trabalho. | Este artefato ainda esta incompleto e precisa ser confrontado com a secao 01 da rubrica. |
| `02-Visao-e-Escopo` | Problema, posicionamento, stakeholders, necessidades e escopo. | Verificar cobertura dos oito criterios de visao e escopo. |
| `03-Requisitos-Nao-Funcionais` | Qualidades, interfaces, restricoes, licencas e documentacao. | Verificar se os requisitos sao claros, verificaveis e coerentes com o prototipo. |
| `04-Historias-de-Usuario` | Historias correspondentes as funcionalidades do sistema. | Conferir cobertura funcional e uso do formato `Como... eu quero... para...`. |
| `05-Arquitetura` | Decisoes, camadas, mecanismos e perspectivas arquiteturais. | Conferir se a arquitetura descrita corresponde ao codigo implementado. |
| `06-Interface` | Storyboards, wireframes e projeto de interface. | Comparar os fluxos desenhados com as telas reais do prototipo. |
| `07-Banco-de-Dados` | Projeto fisico, tabelas, chaves, relacionamentos e diagrama. | Comparar o projeto com os modelos e restricoes presentes no codigo. |
| `08-Prototipo` | Codigo, plano, registros de implementacao, testes e roteiro do video. | Executar os cenarios e verificar o comportamento funcional. |
| `09-Infraestrutura` | Hardware, software, servicos, implantacao e operacao local. | Confirmar que descreve apenas a infraestrutura efetivamente utilizada. |
| `10-Entrega` | PDFs, checklist e orientacoes para montagem do ZIP. | Conferir sincronizacao, integridade e completude dos arquivos finais. |

## Artefatos Produzidos

Os seguintes documentos possuem fonte Markdown e PDF correspondente em `10-Entrega/Arquivos-PDF`:

| Artefato | Fonte para revisao | Situacao atual |
| --- | --- | --- |
| Visao e escopo | [[02-Visao-e-Escopo/Documento-de-Visao-e-Escopo|Documento de Visao e Escopo]] | Produzido e exportado. |
| Requisitos nao funcionais | [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]] | Produzido e exportado. |
| Historias de usuario | [[04-Historias-de-Usuario/Historias-de-Usuario|Historias de Usuario]] | Produzido e exportado. |
| Arquitetura | [[05-Arquitetura/Architecture-Notebook|Caderno de Arquitetura]] | Produzido e exportado. |
| Projeto de interface | [[06-Interface/Projeto-de-Interface|Projeto de Interface]] | Produzido com seis storyboards e exportado. |
| Projeto fisico do banco | [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Fisico de Banco de Dados]] | Produzido com diagrama e exportado. |
| Infraestrutura | [[09-Infraestrutura/Descricao-da-Infraestrutura|Descricao da Infraestrutura]] | Produzido e exportado. |
| Gerenciamento Kanban | [[01-Gerenciamento-Kanban/Processo-de-Gerenciamento|Processo de Gerenciamento]] | **Incompleto e ainda sem PDF.** |

> [!important] Fonte oficial dos documentos
> Os arquivos Markdown sao as fontes editaveis. Os PDFs sao copias para entrega e devem ser regenerados sempre que a respectiva fonte for alterada.

## Prototipo Implementado

O codigo esta em `08-Prototipo/sistema-kanban`. Trata-se de um monolito modular desenvolvido com Python, Flask, Jinja, SQLAlchemy, Flask-SQLAlchemy, Flask-Login e SQLite. A aplicacao renderiza HTML no servidor e organiza o codigo em apresentacao, servicos de negocio e repositorios de persistencia.

A [[08-Prototipo/Referencia-do-Codigo|Referencia do Codigo]] explica as tecnologias e a execucao. O arquivo `08-Prototipo/sistema-kanban/README.md` contem o procedimento operacional completo. Em resumo, no WSL e dentro da pasta do sistema:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Depois de substituir a `SECRET_KEY` de exemplo no `.env`:

```bash
flask --app run.py init-db
flask --app run.py seed-demo
python run.py
```

O acesso padrao e `http://localhost:5000`. O [[08-Prototipo/Registro-Etapa-10|Registro da Etapa 10]] informa que compilacao, dependencias, inicializacao do banco e rota de login foram verificadas. O teste manual final foi registrado como aprovado, mas a revisao por outro integrante deve repetir os [[08-Prototipo/Cenarios-de-Teste-do-Sistema|Cenarios de Teste do Sistema]] para fornecer uma avaliacao independente.

## Decisoes que Devem Permanecer Coerentes

- O produto e chamado **Sistema Kanban** e a entrega implementada e o **Prototipo 1.0**.
- O prototipo e uma aplicacao local; nao existe implantacao publica nem dependencia de servicos externos.
- Projetos delimitam a participacao e a autorizacao, mas CRUD de projetos nao foi incluido porque nao aparece entre os servicos funcionais exigidos no enunciado.
- Cada quadro possui as colunas obrigatorias `A Fazer`, `Fazendo` e `Feito`.
- O limite WIP gera aviso ao atingir ou ultrapassar o valor, mas nao bloqueia a movimentacao.
- Cycle time vai da primeira entrada em `Fazendo` ate a primeira entrada em `Feito`.
- Lead time vai da criacao do cartao ate a primeira entrada em `Feito`.
- Throughput conta cartoes distintos que entraram em `Feito` no periodo consultado.
- Work-in-progress representa a quantidade atual de cartoes em `Fazendo`.
- O historico registra a posicao inicial e cada movimentacao; as metricas sao calculadas a partir dos dados persistidos.
- Suposicoes adotadas para preencher lacunas do enunciado devem estar identificadas como suposicoes ou decisoes de projeto.

## Pendencias Conhecidas

No momento desta nota, as pendencias para concluir a entrega sao:

1. Completar o [[01-Gerenciamento-Kanban/Processo-de-Gerenciamento|Processo de Gerenciamento]], descrevendo atividades, metodo Kanban, colunas, politicas e informacoes dos cartoes do projeto.
2. Exportar o PDF do processo de gerenciamento depois da revisao.
3. Gravar o video conforme [[08-Prototipo/Video-Demonstrativo|Video Demonstrativo]], cobrindo os cenarios de sucesso.
4. Revisar cada item da rubrica e registrar somente os criterios efetivamente atendidos.
5. Montar, descompactar e conferir o ZIP final conforme [[10-Entrega/Montagem-do-ZIP|Montagem do ZIP]].
6. Definir o nome final do ZIP de acordo com a matricula e com a orientacao do professor para trabalho individual.
7. Realizar a verificacao contra virus e o envio final.

As antigas imagens de exemplo do Trello foram removidas do vault e nao devem ser consideradas evidencias atuais do gerenciamento Kanban.

## Roteiro Sugerido para o Revisor

### 1. Validar o escopo

- Ler o enunciado original e a leitura consolidada.
- Marcar qualquer funcionalidade obrigatoria ausente ou funcionalidade adicionada sem justificativa.
- Verificar se `A Fazer`, `Fazendo` e `Feito` aparecem de forma consistente em documentos, interface, banco e codigo.

### 2. Auditar a rubrica documental

- Percorrer a [[00-Referencia/Rubrica-e-Checklist|rubrica]] item por item.
- Para cada criterio, registrar o arquivo e a secao que fornecem a evidencia.
- Nao considerar um criterio atendido apenas porque existe um arquivo com o nome esperado.
- Apontar contradicoes, termos indefinidos, suposicoes nao identificadas e conteudo que nao corresponda ao prototipo.

### 3. Testar o prototipo

- Preparar um banco de demonstracao e executar CT01 a CT06 na ordem documentada.
- Confirmar os CRUDs de quadro, raia e cartao.
- Testar movimentacao entre coluna e raia, aviso WIP e as quatro metricas.
- Encerrar e reiniciar a aplicacao para confirmar a persistencia.
- Registrar passos, resultado observado e eventual falha reproduzivel.

### 4. Comparar projeto e implementacao

- Comparar telas reais com os storyboards.
- Comparar modelos do codigo com o diagrama e o catalogo do banco.
- Comparar camadas e dependencias do codigo com o caderno de arquitetura.
- Comparar comandos, variaveis e ambiente real com a descricao da infraestrutura.

### 5. Verificar a entrega

- Abrir todos os PDFs e conferir cortes, paginas vazias, imagens ilegiveis e caracteres incorretos.
- Confirmar que cada PDF corresponde a versao atual do Markdown.
- Verificar se o video mostra um cenario de sucesso para cada servico.
- Conferir se o ZIP final contem documentos, prototipo e video, sem `.env`, banco com dados reais, ambiente virtual ou segredos.

## Formato Esperado do Parecer

Para facilitar as correcoes, o revisor pode registrar o retorno nesta ordem:

1. **Bloqueadores:** itens obrigatorios ausentes ou comportamento que impede a entrega.
2. **Divergencias da rubrica:** criterio, evidencia atual e correcao necessaria.
3. **Inconsistencias internas:** diferencas entre documento, interface, banco e codigo.
4. **Falhas do prototipo:** passos para reproduzir, resultado esperado e resultado observado.
5. **Ajustes editoriais:** clareza, ortografia, diagramacao e legibilidade.
6. **Conclusao:** alinhado, alinhado com ressalvas ou nao alinhado ao pedido do professor.

> [!warning] Estado atual
> O material ainda nao deve ser considerado pronto para envio enquanto o gerenciamento Kanban, o video, a revisao integral da rubrica e a montagem do ZIP permanecerem pendentes.
