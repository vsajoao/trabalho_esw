---
title: Registro da Etapa 8
date: 2026-06-21
status: concluida
tags:
  - prototipo
  - implementacao
  - interface
---

# Registro da Etapa 8 - Fidelidade da Interface

## Estado

Concluida.

## Arquivos alterados

- `08-Prototipo/Plano-de-Implementacao.md`
- `08-Prototipo/Registro-Etapa-8.md`
- `08-Prototipo/sistema-kanban/app/static/css/app.css`
- `08-Prototipo/sistema-kanban/app/templates/base.html`
- `08-Prototipo/sistema-kanban/app/templates/cartao_detalhes.html`
- `08-Prototipo/sistema-kanban/app/templates/cartao_excluir.html`
- `08-Prototipo/sistema-kanban/app/templates/cartao_formulario.html`
- `08-Prototipo/sistema-kanban/app/templates/configuracoes_quadro.html`
- `08-Prototipo/sistema-kanban/app/templates/metricas_quadro.html`
- `08-Prototipo/sistema-kanban/app/templates/quadro_detalhes.html`
- `08-Prototipo/sistema-kanban/app/templates/quadro_excluir.html`
- `08-Prototipo/sistema-kanban/app/templates/quadros.html`
- `08-Prototipo/sistema-kanban/app/templates/raia_excluir.html`
- `08-Prototipo/sistema-kanban/app/templates/raia_formulario.html`

## Decisoes ou suposicoes

- O quadro Kanban usa um conteiner de ate `80rem`; as demais telas conservam a largura de leitura anterior.
- Trilhas contextuais tornam identificaveis os caminhos entre projetos, quadros, quadro Kanban, configuracoes, cartoes e metricas.
- Mensagens exibem os prefixos textuais `Sucesso:`, `Erro:` e `Aviso:`, alem do tratamento visual existente.
- O chip das colunas identifica `WIP` por texto e colunas no limite exibem um aviso textual persistente.
- A acao de criacao no quadro passou de um sinal `+` isolado para `+ Novo cartao`.
- Prioridades sao apresentadas com inicial maiuscula, preservando os valores persistidos.
- Formularios e confirmacoes receberam rotulos de acao equivalentes; o formulario `Mover para` continua sendo a alternativa por teclado ao drag-and-drop.
- Nenhum servico, repositorio, modelo, rota ou regra de negocio foi alterado.

## Verificacoes do agente

- Comparacao das telas com os seis storyboards, seus wireframes e `RI-IU-01` a `RI-IU-10`.
- Compilacao dos modulos Python concluida sem erros.
- Os 16 templates foram carregados pelo Jinja sem erro de sintaxe.
- As 21 rotas Flask foram enumeradas sem alteracao de endpoints ou metodos.
- Login, cadastro e folha de estilos responderam com `HTTP 200` e os marcadores esperados.
- `git diff --check` nao encontrou erros de espacos ou formatacao do patch.

## Roteiro de teste manual

Na pasta `08-Prototipo/sistema-kanban`:

```bash
source .venv/bin/activate
python run.py
```

Execute o roteiro primeiro no Chromium e depois no Firefox, usando somente instrucoes e elementos visiveis:

1. Abra `http://localhost:5000`, crie uma conta, provoque uma validacao de campo e entre com uma conta participante. Confirme os rotulos textuais de erro e sucesso.
2. Selecione um projeto; crie, consulte, edite e abra a confirmacao de exclusao de um quadro. Cancele a exclusao e confirme que o quadro permanece.
3. Abra `Configuracoes`; crie e edite uma raia, configure limites WIP vazio, zero e positivo e abra a confirmacao de exclusao de raia. Confirme terminologia e posicionamento equivalentes das acoes.
4. Volte ao quadro e confirme as tres colunas, as raias, o texto `WIP quantidade/limite`, o aviso textual ao atingir o limite e a acao visivel `+ Novo cartao` em cada celula.
5. Crie um cartao e confirme identificador, nome, responsavel, data limite, prioridade e descricao no formulario, no quadro e nos detalhes. Abra a confirmacao de exclusao e cancele.
6. Sem usar drag-and-drop, navegue com `Tab` ate `Mover para`, escolha coluna e raia, envie o formulario e confirme as mensagens de sucesso e eventual aviso WIP. Verifique que o foco possui contorno visivel.
7. Use o drag-and-drop com mouse ou touchpad e confirme que o mesmo cartao aparece no destino com os demais dados preservados.
8. Abra `Metricas`, altere o periodo e confira throughput, WIP, cycle time, lead time e suas definicoes. Use a trilha para retornar ao quadro.
9. Percorra as trilhas entre projetos, quadros, quadro, configuracoes, cartao e metricas. Confirme que nenhuma informacao obrigatoria depende apenas de cor.
10. Repita o fluxo no segundo navegador e confirme que o quadro permanece orientado a tela de computador e que nao ha sobreposicao ou texto ilegivel.

## Resultado do teste manual

Aprovado pelo usuario em 2026-06-21, sem relato de falhas.

## Pendencias

Nenhuma na Etapa 8.

## Commit

`3bf029c` (`etapa 8: alinhar interface aos storyboards`).
