# Templater

## Fonte e identidade

- Plugin local: `.obsidian/plugins/templater-obsidian/manifest.json`
- ID local: `templater-obsidian`
- Versao local observada: `2.18.1`
- Fonte principal: <https://github.com/SilentVoid13/Templater>
- Documentacao: <https://silentvoid13.github.io/Templater/>

## O que o plugin faz

Templater permite criar templates dinamicos no Obsidian. A documentacao define uma linguagem de templates que insere variaveis, resultados de funcoes e tambem pode executar JavaScript.

## Sintaxe essencial

Comando de interpolacao, que escreve o resultado no arquivo:

```markdown
<% tp.file.title %>
```

Comando de execucao JavaScript, que executa codigo e nao imprime por padrao:

```markdown
<%* /* codigo JS */ %>
```

Funcoes uteis para este vault:

- `tp.file.title`: titulo do arquivo atual.
- `tp.file.creation_date("YYYY-MM-DD")`: data de criacao.
- `tp.file.last_modified_date("YYYY-MM-DD")`: ultima modificacao.
- `tp.file.cursor()`: posicao do cursor apos inserir template.
- `tp.file.include("[[Nota]]")`: incluir conteudo de outra nota.
- `tp.file.create_new(...)`, `tp.file.move(...)`, `tp.file.rename(...)`: funcoes com efeitos colaterais; usar com cautela.

## Quando usar neste projeto

Use Templater para padronizar criacao de artefatos recorrentes:

- Template de artefato de entrega com secoes, status e links para rubrica.
- Template de historia de usuario com "Como..., eu quero..., para..." e criterios de aceite.
- Template de cenario de teste para o video demonstrativo.
- Template de registro de decisao arquitetural.

## Quando nao usar

- Nao usar Templater para produzir conteudo final se um Markdown simples resolve.
- Nao executar JavaScript, comandos de sistema, movimentacao de arquivos ou criacao automatica de multiplos arquivos sem pedido explicito.
- Nao colocar logica complexa em templates do trabalho; templates devem ser previsiveis e faceis de revisar.
- Nao depender de Templater para o PDF final: o Markdown resultante deve ser legivel mesmo depois da expansao do template.

## Cuidados

A documentacao do Templater alerta que o plugin permite executar JavaScript arbitrario e comandos de sistema. Portanto:

- So usar templates de fontes confiaveis.
- Preferir interpolacoes simples.
- Pedir confirmacao antes de adicionar `<%* ... %>` com logica nao trivial.
- Nunca adicionar comandos de sistema em templates sem autorizacao explicita.

## Regras para Codex

- Se o usuario pedir um template, criar um arquivo Markdown de template claro, com placeholders e pouca automacao.
- Se o usuario pedir um artefato final, escrever a nota final diretamente; nao entregar apenas um template.
- Usar nomes sem acentos para arquivos de template.
- Explicar quais partes sao Templater e quais sao texto estatico quando adicionar sintaxe `<% ... %>`.
