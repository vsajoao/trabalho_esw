---
title: Registro da Etapa 5
date: 2026-06-21
status: concluida
tags:
  - prototipo
  - implementacao
  - cartoes
---

# Registro da Etapa 5

## Escopo

Implementacao do gerenciamento de cartoes definida na Etapa 5 de [[Plano-de-Implementacao|Plano de Implementacao]]. Movimentacao e metricas nao foram iniciadas.

## Arquivos alterados

- `sistema-kanban/app/repositorios/cartoes.py`: consultas de cartoes, posicoes e participantes do projeto.
- `sistema-kanban/app/servicos/cartoes.py`: validacoes, autorizacao e transacoes do CRUD, incluindo o evento inicial.
- `sistema-kanban/app/servicos/quadros.py`: composicao dos cartoes por raia e coluna.
- `sistema-kanban/app/apresentacao/routes.py`: rotas protegidas de criacao, consulta, edicao e exclusao.
- `sistema-kanban/app/templates/quadro_detalhes.html`: exibicao dos cartoes e criacao no contexto de cada posicao.
- `sistema-kanban/app/templates/cartao_formulario.html`: formulario com todos os dados obrigatorios.
- `sistema-kanban/app/templates/cartao_detalhes.html`: consulta completa do cartao.
- `sistema-kanban/app/templates/cartao_excluir.html`: confirmacao que identifica o cartao.
- `sistema-kanban/app/static/css/app.css`: estilos das celulas, cartoes, formulario e detalhes.
- `sistema-kanban/README.md`: uso do gerenciamento de cartoes.
- `Plano-de-Implementacao.md`: estado e registro da etapa.

## Decisoes e suposicoes

- A acao `Novo cartao` pertence a uma combinacao explicita de raia e coluna, conforme o Storyboard 04.
- A edicao preserva a raia e a coluna atuais. Alterar a posicao pertence exclusivamente a Etapa 6.
- O responsavel e selecionado entre os participantes atuais do projeto e a participacao volta a ser validada no servidor ao salvar.
- As prioridades sao persistidas como `baixa`, `media` e `alta`; a interface apresenta tambem o rotulo textual, sem depender somente da cor.
- Quando um limite WIP esta configurado, o chip fica verde abaixo do limite e vermelho ao atingir ou ultrapassar o limite. A proporcao `quantidade/limite` e o rotulo acessivel preservam a informacao sem depender somente da cor; o texto de aviso separado foi removido.
- A acao de criar cartao e apresentada como um botao verde com `+` depois dos cartoes existentes na celula; seu rotulo acessivel identifica a coluna e a raia.
- O fundo cinza envolve somente a lista quando existem cartoes. O botao `+` permanece fora desse fundo, abaixo da lista e centralizado, inclusive quando a posicao esta vazia.
- A criacao do cartao e do evento `criacao` ocorre em uma unica transacao. O evento possui origens nulas, destinos completos, usuario autenticado e instante UTC fornecido pelo banco.
- A edicao nao cria evento de historico, pois nao representa movimentacao. A exclusao remove o evento inicial em cascata.

## Verificacoes do agente

- Compilacao dos modulos Python e enumeracao das rotas Flask concluidas.
- Criacao valida verificada com identificador unico, participante responsavel, data ISO, prioridade permitida e textos obrigatorios.
- Evento inicial verificado com tipo `criacao`, origens nulas, raia e coluna de destino e usuario executor.
- Campos vazios, data inexistente, prioridade fora da lista, identificador duplicado e responsavel nao participante foram rejeitados sem gravacao.
- Consulta, edicao e paginas de confirmacao foram renderizadas com cliente Flask e banco SQLite temporario.
- Edicao preservou a posicao e manteve somente o evento inicial; exclusao removeu cartao e historico em cascata.
- `git diff --check` nao encontrou erros de espacos ou formatacao do patch.
- Ajuste solicitado durante o teste: o texto de aviso WIP foi removido e os estados verde e vermelho do chip foram verificados na renderizacao.
- Ajuste solicitado durante o teste: a acao textual `Novo cartao` foi substituida pelo botao verde `+`, posicionado depois do ultimo cartao da celula.
- Ajuste solicitado durante o teste: o fundo cinza passou a existir somente quando ha cartoes, e o botao `+` foi centralizado abaixo desse fundo.

## Roteiro de teste manual

Na pasta `08-Prototipo/sistema-kanban`:

```bash
source .venv/bin/activate
flask --app run.py init-db
python run.py
```

1. Entre com uma conta participante e abra um quadro que possua pelo menos uma raia.
2. Em uma combinacao de raia e coluna, selecione `Novo cartao`. Crie `KAN-20` com nome, responsavel participante, data limite valida, prioridade e descricao.
3. Confirme a mensagem de sucesso, consulte todos os dados e volte ao quadro. Verifique que o cartao aparece na raia e coluna escolhidas e que a contagem WIP da coluna foi atualizada.
4. Edite identificador, nome, responsavel, data limite, prioridade e descricao. Confirme os novos dados e que a posicao nao mudou.
5. Tente criar ou editar separadamente com cada campo obrigatorio vazio, data inexistente como `2026-02-30`, prioridade adulterada fora de `baixa`, `media` e `alta`, identificador `KAN-20` repetido e identificador de um usuario nao participante. Confirme que cada caso e rejeitado com mensagem controlada.
6. Recarregue a pagina, reinicie a aplicacao e confirme que o cartao e suas alteracoes permanecem.
7. Abra a exclusao, confira que a confirmacao identifica `KAN-20`, cancele e confirme que o cartao permanece. Depois confirme a exclusao e verifique que ele desaparece do quadro.
8. Agora tente excluir a raia que continha somente o cartao removido e confirme que a operacao funciona, evidenciando que o historico foi removido em cascata.
9. Crie outro cartao e, antes de exclui-lo, tente excluir sua raia. Confirme que a integridade rejeita a exclusao da raia ocupada.
10. Com uma conta nao participante, tente abrir diretamente as URLs salvas do cartao e de suas acoes. Confirme o redirecionamento para `/projetos` com mensagem controlada.

## Teste manual

Aprovado pelo usuario em 2026-06-21, apos os ajustes visuais do chip WIP, do botao de criacao e do fundo da lista de cartoes.

## Resultado

Etapa 5 concluida. A implementacao foi registrada no commit `7ffc01e` (`etapa 5: implementar gerenciamento de cartoes`), sem pendencias.
