# Uso dos plugins no projeto ESW

## Objetivo

Orientar Codex a usar Excalidraw, Templater e Kanban de forma correta para produzir os artefatos do trabalho pratico de Engenharia de Software sobre um sistema Kanban.

## Fontes obrigatorias antes de trabalhar

Antes de alterar qualquer artefato do trabalho, ler:

- `00-Referencia/Leitura-do-Enunciado.md`
- `00-Referencia/Rubrica-e-Checklist.md`
- O arquivo-alvo do artefato

Quando o pedido envolver um plugin, ler tambem o resumo correspondente nesta pasta.

## Papel de cada plugin

- Kanban: acompanhar o trabalho no vault. Nao editar sem pedido explicito.
- Excalidraw: criar diagramas e wireframes que complementam artefatos textuais.
- Templater: padronizar notas e artefatos recorrentes, com automacao minima.

## Mapeamento por artefato

| Artefato | Plugin recomendado | Uso |
| --- | --- | --- |
| Processo de gerenciamento | Kanban | Referenciar o quadro e suas politicas; editar quadro so se pedido. |
| Visao e escopo | Nenhum por padrao | Texto estruturado com wikilinks. |
| Requisitos nao funcionais | Templater opcional | Padronizar se houver muitos requisitos. |
| Historias de usuario | Templater opcional | Padronizar historias e criterios de aceite. |
| Arquitetura | Excalidraw | Diagrama de componentes/modulos e possivel fluxo de dados. |
| Interface | Excalidraw | Wireframes e storyboards. |
| Banco de dados | Excalidraw | Diagrama fisico/relacional; texto continua obrigatorio. |
| Prototipo e testes | Templater opcional | Templates de cenario de teste e roteiro de video. |
| Infraestrutura | Excalidraw opcional | Diagrama simples de implantacao se solicitado. |

## Regras de escrita

- Escrever em portugues.
- Manter nomes de arquivos e pastas sem acentos.
- Usar wikilinks para notas internas.
- Nao inventar requisitos alem do PDF; quando precisar completar algo, marcar como suposicao ou decisao de projeto.
- Cada artefato deve responder diretamente aos itens da rubrica.
- O desenho nunca substitui a descricao textual exigida.

## Skills instaladas

As skills em `.agents/skills/kepano` devem ser consideradas conforme o pedido:

- `obsidian-markdown`: notas Markdown, propriedades, wikilinks, embeds e callouts.
- `obsidian-cli`: interacao com Obsidian aberto, quando aplicavel.
- `json-canvas`: arquivos `.canvas`.
- `obsidian-bases`: arquivos `.base`.
- `defuddle`: extracao limpa de paginas web em Markdown.

## Politica de seguranca

- Nao executar JavaScript de Templater ou scripts do Excalidraw sem pedido explicito.
- Nao baixar scripts de bibliotecas de plugins sem autorizacao.
- Nao alterar configuracoes em `.obsidian/plugins/*/data.json` sem pedido explicito.
- Nao editar o quadro Kanban sem pedido explicito do usuario.
