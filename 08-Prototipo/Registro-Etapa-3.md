---
title: Registro da Etapa 3
date: 2026-06-21
status: concluida
tags:
  - prototipo
  - implementacao
  - quadros
---

# Registro da Etapa 3

## Escopo

Implementacao do gerenciamento de quadros definida na Etapa 3 de [[Plano-de-Implementacao|Plano de Implementacao]]. Raias, limite WIP, cartoes, movimentacoes e metricas nao foram iniciados.

## Arquivos alterados

- `sistema-kanban/app/repositorios/quadros.py`: consultas de quadros e colunas e operacoes de persistencia.
- `sistema-kanban/app/servicos/quadros.py`: validacao, autorizacao e transacoes do CRUD de quadros.
- `sistema-kanban/app/apresentacao/routes.py`: rotas de lista, criacao, consulta, edicao e exclusao confirmada.
- `sistema-kanban/app/templates/projetos.html`: acesso aos quadros de cada projeto.
- `sistema-kanban/app/templates/quadros.html`: lista e estado vazio dos quadros.
- `sistema-kanban/app/templates/quadro_formulario.html`: formulario reutilizado na criacao e edicao.
- `sistema-kanban/app/templates/quadro_detalhes.html`: consulta do quadro e das colunas obrigatorias.
- `sistema-kanban/app/templates/quadro_excluir.html`: confirmacao que identifica o quadro.
- `sistema-kanban/app/static/css/app.css`: estilos das novas listas, acoes, formulario e colunas.
- `sistema-kanban/README.md`: uso do gerenciamento de quadros.
- `Plano-de-Implementacao.md`: estado e registro da etapa.

## Decisoes e suposicoes

- O nome do quadro e obrigatorio porque identifica o artefato nas operacoes e na confirmacao de exclusao. A descricao permanece opcional conforme o projeto fisico; valor vazio e persistido como nulo.
- As colunas `A Fazer`, `Fazendo` e `Feito` sao criadas com ordens `0`, `1` e `2` na mesma transacao do quadro.
- As colunas obrigatorias nao possuem rotas de criacao, edicao ou exclusao. As restricoes do banco tambem limitam seus nomes aos tres valores definidos.
- Uma consulta que nao encontra participacao retorna mensagem controlada de indisponibilidade e redireciona para os projetos, sem apresentar dados do recurso solicitado.
- A exclusao usa `POST` somente depois de uma pagina de confirmacao por `GET`, que informa explicitamente o nome do quadro afetado.

## Verificacoes do agente

- Compilacao dos modulos Python concluida.
- Lista vazia, validacao de nome obrigatorio, criacao, consulta e edicao verificadas com cliente Flask e banco SQLite temporario.
- Quadro novo apresentou exatamente `A Fazer`, `Fazendo` e `Feito`, nas ordens de zero a dois.
- Conta participante acessou todas as operacoes; conta nao participante foi negada na lista, criacao, consulta, edicao e exclusao por URL direta.
- Exclusao confirmada removeu o quadro e suas colunas em cascata.
- `git diff --check` nao encontrou erros de espacos ou formatacao do patch.

## Roteiro de teste manual

Na pasta `08-Prototipo/sistema-kanban`:

```bash
source .venv/bin/activate
flask --app run.py init-db
python run.py
```

1. Entre com uma conta participante e, em `/projetos`, selecione `Acessar quadros` no projeto demonstrativo.
2. Confirme que a lista vazia orienta a criar o primeiro quadro, caso o projeto ainda nao possua quadros.
3. Selecione `Criar quadro`, deixe o nome vazio e confirme que o sistema rejeita o envio com erro associado ao campo.
4. Crie um quadro com nome e descricao. Confirme a mensagem de sucesso e a exibicao de exatamente `A Fazer`, `Fazendo` e `Feito`.
5. Volte a lista, recarregue a pagina, encerre a aplicacao com `Ctrl+C`, execute `python run.py` novamente e confirme que o quadro permanece.
6. Edite nome e descricao, salve e confirme os novos valores tanto nos detalhes quanto na lista.
7. Selecione `Excluir quadro`, confira se a confirmacao identifica o nome correto e use `Cancelar`; confirme que nada foi excluido.
8. Volte a confirmacao, conclua a exclusao e confirme a mensagem de sucesso e a ausencia do quadro na lista.
9. Para validar autorizacao, crie ou use outra conta que nao participe do projeto. Autentique essa conta e tente abrir diretamente a URL da lista salva no passo 1 e a URL de detalhes salva no passo 4; confirme o redirecionamento para `/projetos` com mensagem controlada de indisponibilidade.

## Teste manual

Aprovado pelo usuario em 2026-06-21, sem relato de falhas.

## Resultado

Etapa 3 concluida. A implementacao foi registrada no commit `4fec052` (`etapa 3: implementar gerenciamento de quadros`), sem pendencias.
