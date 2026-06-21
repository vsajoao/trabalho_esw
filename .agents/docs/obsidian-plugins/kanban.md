# Kanban

## Fonte e identidade

- Plugin local: `.obsidian/plugins/obsidian-kanban/manifest.json`
- ID local: `obsidian-kanban`
- Versao local observada: `2.0.51`
- Fonte principal: <https://github.com/obsidian-community/obsidian-kanban>
- Documentacao: <https://publish.obsidian.md/kanban>

## O que o plugin faz

Kanban cria quadros Kanban baseados em Markdown dentro do Obsidian. O proprio README/documentacao descreve o plugin como "Markdown-backed", o que significa que o arquivo continua legivel e editavel como Markdown.

## Formato usado neste vault

O quadro atual fica em `01-Gerenciamento-Kanban/Quadro-Kanban.md` e usa este formato:

```markdown
---

kanban-plugin: board

---

## A Fazer

- [ ] Produzir gerenciamento Kanban

## Fazendo

## Feito
```

As colunas do trabalho devem permanecer:

- `A Fazer`
- `Fazendo`
- `Feito`

Os cartoes devem ser itens Markdown de checklist:

```markdown
- [ ] Nome do cartao
```

## Quando usar neste projeto

Use o Kanban como quadro de acompanhamento do trabalho pratico:

- Consultar progresso geral.
- Entender quais artefatos ainda estao pendentes.
- Planejar atividades quando o usuario pedir.
- Atualizar cartoes somente quando o usuario pedir explicitamente.

## Quando nao usar

- Nao editar `01-Gerenciamento-Kanban/Quadro-Kanban.md` automaticamente apos toda mudanca.
- Nao usar o Kanban do Obsidian como substituto do sistema Kanban que sera prototipado; o quadro do vault e apenas gerenciamento do trabalho.
- Nao alterar o frontmatter `kanban-plugin: board`.
- Nao renomear as colunas obrigatorias sem autorizacao.

## Regras para Codex

- Se o usuario pedir "atualize o kanban", preservar frontmatter e formato de checklist.
- Se mover cartoes, manter exatamente um cartao por linha.
- Se adicionar cartoes, usar nomes curtos e verificaveis.
- Se um cartao precisar de detalhes, documentar os detalhes no artefato apropriado, nao dentro do quadro.
- Antes de editar o quadro, ler tambem `01-Gerenciamento-Kanban/Processo-de-Gerenciamento.md`.
