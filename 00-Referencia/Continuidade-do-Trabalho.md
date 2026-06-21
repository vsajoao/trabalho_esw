---
title: Continuidade do Trabalho
date: 2026-06-20
status: ativo
tags:
  - referencia
  - continuidade
  - entrega
---

# Continuidade do Trabalho

## Finalidade

Esta nota registra o estado do vault e as decisões adotadas para permitir a continuação do trabalho em uma nova conversa sem reconstruir todo o contexto.

Antes de alterar qualquer artefato, leia:

1. `AGENTS.md`
2. Esta nota
3. [[Leitura-do-Enunciado|Leitura do Enunciado]]
4. [[Rubrica-e-Checklist|Rubrica e Checklist]]
5. [[Mapeamento-de-Templates|Mapeamento de Templates]]
6. O arquivo-alvo

## Contexto do Projeto

O vault contém os artefatos do trabalho prático de Engenharia de Software e o planejamento de um protótipo web de Sistema Kanban. O enunciado exige cadastro, autenticação, participação em projetos, quadros, raias, cartões, movimentações, limite WIP e métricas de fluxo.

O Markdown é a fonte oficial dos documentos. Os templates ODT fornecidos pelo professor orientam a estrutura, mas o enunciado e a rubrica determinam a cobertura obrigatória.

## Estado dos Artefatos Revisados

| Artefato | Fonte | Template | PDF | Estado |
| --- | --- | --- | --- | --- |
| Visão e escopo | [[02-Visao-e-Escopo/Documento-de-Visao-e-Escopo|Documento de Visão e Escopo]] | [[templates/vision_tpl.odt|Vision]] | `10-Entrega/Arquivos-PDF/Documento-de-Visao-e-Escopo.pdf` | Refatorado, validado e sincronizado |
| Requisitos não funcionais | [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|System-Wide Requirements]] | [[templates/systemwide_req_spec.odt|System-Wide Requirements Specification]] | `10-Entrega/Arquivos-PDF/Requisitos-Nao-Funcionais.pdf` | Refatorado, validado e sincronizado |
| Histórias de usuário | [[04-Historias-de-Usuario/Historias-de-Usuario|Histórias de Usuário]] | Sem template obrigatório | `10-Entrega/Arquivos-PDF/Historias-de-Usuario.pdf` | Produzido e sincronizado; HU12 ajustada |
| Arquitetura | [[05-Arquitetura/Architecture-Notebook|Caderno de Arquitetura]] | [[templates/architecture-notebook.odt|Architecture Notebook]] | `10-Entrega/Arquivos-PDF/Architecture-Notebook.pdf` | Refatorado conforme o template, validado e sincronizado |
| Projeto de interface | [[06-Interface/Projeto-de-Interface|Projeto de Interface]] | Sem template obrigatório | `10-Entrega/Arquivos-PDF/Projeto-de-Interface.pdf` | Produzido com seis storyboards, validado e sincronizado |
| Projeto físico de banco de dados | [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Físico de Banco de Dados]] | Sem template obrigatório | `10-Entrega/Arquivos-PDF/Projeto-Fisico-de-Banco-de-Dados.pdf` | Produzido com diagrama SVG, validado e sincronizado |

## Decisões Consolidadas

- Escrever o conteúdo em português e manter nomes de arquivos e pastas sem acentos.
- Usar `Sistema Kanban` como nome do produto e `Protótipo 1.0` como versão planejada.
- Traduzir para português a hierarquia conceitual dos templates.
- Remover instruções editoriais, textos em `InfoBlue` e placeholders das versões finais.
- Complementar templates quando a rubrica exigir conteúdo não previsto no modelo.
- Adotar Python, Flask, Jinja e SQLite na implementação do Protótipo 1.0, organizados como monólito modular em camadas.
- Usar Flask-SQLAlchemy e SQLAlchemy para persistência, Flask-Login para sessão e Werkzeug para hash de senhas.
- Renderizar as páginas no servidor e não criar uma SPA nem uma API REST pública no Protótipo 1.0.
- Configurar o SQLite com chaves estrangeiras, modo WAL e tempo de espera para bloqueios, mantendo transações de escrita breves e atômicas.
- Tratar conformidade em termos gerais, sem alegar certificações nem citar leis ou normas específicas.
- Manter o limite WIP como aviso quando atingido ou ultrapassado; o Protótipo 1.0 não exige bloqueio automático.
- Definir cycle time da primeira entrada em `Fazendo` até a primeira entrada em `Feito`.
- Definir lead time da criação do cartão até sua primeira entrada em `Feito`.
- Definir throughput como cartões distintos que entraram em `Feito` no período consultado.
- Definir work-in-progress como a quantidade atual de cartões em `Fazendo`.
- A HU12 já foi atualizada para refletir essa definição de work-in-progress.
- O projeto de interface usa seis storyboards, cada um composto por quatro wireframes de baixa fidelidade.
- Os wireframes são mantidos em SVG editável e exportados para PNG para garantir compatibilidade com Obsidian, Pandoc e XeLaTeX.
- A seleção de projetos é representada na interface, mas não foi acrescentado CRUD de projetos, pois esse serviço não é exigido pelo enunciado.
- O projeto físico usa oito tabelas relacionais, calcula as métricas sob demanda e registra a posição inicial e as movimentações dos cartões em `historico_cartoes`.
- O diagrama físico é mantido somente em SVG editável; não há fonte Excalidraw para esse artefato.

## Metas de Qualidade Definidas

- Pelo menos 95% das operações comuns devem concluir em até 2 segundos.
- Um quadro com até 300 cartões deve carregar em até 3 segundos.
- Métricas baseadas em até 1.000 movimentações devem ser calculadas em até 3 segundos.
- O sistema deve manter funcionamento correto com pelo menos cinco sessões autenticadas simultâneas.
- Operações confirmadas devem permanecer persistidas após recarregamento e reinicialização controlada.

## Padrão de Exportação e Validação

Os PDFs revisados foram gerados com Pandoc e XeLaTeX usando:

```bash
pandoc ARQUIVO.md -o ARQUIVO.pdf \
  --pdf-engine=xelatex \
  -V papersize:letter \
  -V geometry:margin=1in \
  -V lang=pt-BR \
  -V fontsize=10pt
```

Para o Projeto de Interface, também foram usados `--resource-path=06-Interface`, `-f markdown+wikilinks_title_after_pipe` e o pacote LaTeX `float` com posicionamento `H`. Esses parâmetros resolvem as imagens relativas, apresentam os títulos dos wikilinks sem a sintaxe do Obsidian e mantêm cada wireframe junto ao respectivo storyboard.

Para o Projeto Físico de Banco de Dados, o SVG foi renderizado temporariamente em PNG para o XeLaTeX, pois `rsvg-convert` não está instalado. A página do diagrama usa os pacotes LaTeX `graphicx`, `float` e `pdflscape`; o SVG permanece como única fonte visual editável no vault.

Após a geração:

1. Validar estrutura e número de páginas com `mutool info`.
2. Extrair texto com `mutool draw -F txt` para conferir títulos e conteúdo.
3. Renderizar todas as páginas em PNG e inspecionar cortes, sobreposições e legibilidade.
4. Substituir o PDF da entrega somente depois da validação.
5. Se uma fonte Markdown já exportada for alterada, regenerar também seu PDF.

## Próximo Ponto de Trabalho

Pela [[10-Entrega/Checklist-da-Entrega#Ordem Recomendada de Producao|ordem recomendada]], o próximo ponto de trabalho é construir o protótipo conforme o [[05-Arquitetura/Architecture-Notebook|Caderno de Arquitetura]], o [[06-Interface/Projeto-de-Interface|Projeto de Interface]] e o [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Físico de Banco de Dados]].

Depois do protótipo, a ordem prevista é executar os testes, gravar o vídeo, concluir a infraestrutura e finalizar o processo de gerenciamento.

## Pendências Conhecidas

- Não existe código-fonte do protótipo; a pilha definida na arquitetura ainda precisa ser implementada.
- A infraestrutura ainda contém seções a preencher.
- `01-Gerenciamento-Kanban/Quadro-Kanban.md` é referenciado no vault, mas não foi encontrado. Não criar nem editar o quadro sem pedido explícito.
- Este diretório não está inicializado como repositório Git.

## Prompt para Nova Conversa

```text
Estamos continuando o trabalho prático de Engenharia de Software no vault atual. Leia primeiro AGENTS.md e 00-Referencia/Continuidade-do-Trabalho.md. Depois leia 00-Referencia/Leitura-do-Enunciado.md, 00-Referencia/Rubrica-e-Checklist.md, 00-Referencia/Mapeamento-de-Templates.md e os arquivos relacionados ao alvo. Preserve todas as decisões consolidadas na nota e não refaça os artefatos já validados. O próximo ponto recomendado é planejar e construir o protótipo conforme a arquitetura, a interface e o projeto físico de banco de dados. Antes de editar, analise o estado atual e apresente um plano.
```
