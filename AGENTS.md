# AGENTS.md

## Papel neste vault

Este vault apoia o trabalho pratico de Engenharia de Software descrito em `00-Referencia/ESW-TRABALHO-PRATICO.pdf`. O objetivo e produzir artefatos de ESW e um prototipo de sistema Kanban.

Antes de editar artefatos, leia:

- `00-Referencia/Leitura-do-Enunciado.md`
- `00-Referencia/Rubrica-e-Checklist.md`
- O arquivo-alvo

## Convencoes

- Escreva em portugues.
- Mantenha nomes de arquivos e pastas sem acentos.
- Use wikilinks para notas internas do vault.
- Nao invente requisitos fora do enunciado; quando completar lacunas, marque como suposicao ou decisao de projeto.
- Cada artefato deve responder diretamente a rubrica.

## Skills

Use as skills instaladas em `.agents/skills/kepano` quando o pedido combinar com elas:

- `obsidian-markdown` para notas Markdown/Obsidian, wikilinks, embeds, propriedades e callouts.
- `obsidian-cli` para interagir com Obsidian aberto quando isso for util.
- `json-canvas` para arquivos `.canvas`.
- `obsidian-bases` para arquivos `.base`.
- `defuddle` para extrair documentacao web em Markdown limpo.

Ao usar uma skill neste vault, leia primeiro o `SKILL.md` correspondente dentro de `.agents/skills/kepano`. Nao presuma que a copia global da skill existe ou e a versao correta; se o caminho global falhar, use a copia local do vault.

## Plugins do Obsidian

Antes de criar ou alterar conteudo dependente de Excalidraw, Templater ou Kanban, leia `.agents/docs/obsidian-plugins/uso-no-projeto.md` e o resumo do plugin relevante.

- Kanban: o quadro do vault e `01-Gerenciamento-Kanban/Quadro-Kanban.md`; nao edite esse arquivo sem pedido explicito.
- Excalidraw: use para diagramas chave, wireframes e desenhos embutidos nos documentos.
- Templater: use para templates simples; nao adicione JavaScript ou comandos de sistema sem pedido explicito.
