# Excalidraw

## Fonte e identidade

- Plugin local: `.obsidian/plugins/obsidian-excalidraw-plugin/manifest.json`
- ID local: `obsidian-excalidraw-plugin`
- Versao local observada: `1.8.20`
- Fonte principal: <https://github.com/zsviczian/obsidian-excalidraw-plugin>
- Documentacao/wiki: <https://community.sketch-your-mind.com/Wiki>

## O que o plugin faz

Excalidraw integra a ferramenta de desenho Excalidraw ao Obsidian. Ele permite armazenar desenhos no vault, editar desenhos dentro do Obsidian, inserir desenhos em documentos Markdown e criar links entre desenhos, notas e outros arquivos.

## Quando usar neste projeto

Use Excalidraw quando o pedido envolver artefatos visuais que precisam ser incluidos em notas do trabalho:

- Wireframes e storyboards em `06-Interface/`.
- Diagrama de arquitetura em `05-Arquitetura/`.
- Diagrama fisico ou entidade-relacionamento em `07-Banco-de-Dados/`.
- Esbocos de fluxo de uso, navegacao ou componentes do sistema Kanban.

Prefira Excalidraw quando o usuario pedir "desenho", "wireframe", "diagrama visual", "esboco" ou "Excalidraw".

## Quando nao usar

- Nao crie desenhos complexos sem pedido explicito.
- Nao use Excalidraw para tabelas, listas, historias de usuario ou texto corrido.
- Nao use automacoes, scripts, OCR, IA ou recursos externos do Excalidraw sem autorizacao explicita.
- Nao substitua um diagrama Mermaid simples por Excalidraw se o usuario pediu um diagrama textual versionavel.

## Formato e embeds

O uso esperado no vault e criar um arquivo Excalidraw e embuti-lo em uma nota Markdown com wikilink de embed:

```markdown
![[Nome-do-Desenho.excalidraw]]
```

Quando for util controlar largura:

```markdown
![[Nome-do-Desenho.excalidraw|600]]
```

Para exportacao em PDF, preferir que o desenho esteja embutido na nota final do artefato. Se a renderizacao do PDF falhar, exportar PNG/SVG pelo Excalidraw e embutir a imagem exportada.

## Regras para Codex

- Antes de propor Excalidraw, identificar qual artefato do trabalho o desenho apoia.
- Se criar um arquivo de desenho, usar nome sem acentos e relacionado ao artefato, por exemplo `Diagrama-Arquitetura.excalidraw` ou `Wireframe-Quadro-Kanban.excalidraw`.
- Embutir o desenho na nota principal do artefato, nao deixar desenho solto sem link.
- Manter texto explicativo no Markdown; o desenho complementa o documento, nao substitui a descricao exigida pela rubrica.
- Registrar em `07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados.md` o proposito das tabelas mesmo que o diagrama exista.
