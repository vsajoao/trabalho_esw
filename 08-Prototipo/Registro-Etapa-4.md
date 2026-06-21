---
title: Registro da Etapa 4
date: 2026-06-21
status: concluida
tags:
  - prototipo
  - implementacao
  - raias
  - wip
---

# Registro da Etapa 4

## Escopo

Implementacao do gerenciamento de raias e dos limites WIP definida na Etapa 4 de [[Plano-de-Implementacao|Plano de Implementacao]]. Cartoes, movimentacoes e metricas nao foram iniciados.

## Arquivos alterados

- `sistema-kanban/app/repositorios/quadros.py`: consultas e persistencia de raias, contagens por coluna e verificacao de referencias.
- `sistema-kanban/app/servicos/configuracao_quadro.py`: validacao, autorizacao, transacoes do CRUD de raias e configuracao dos limites WIP.
- `sistema-kanban/app/servicos/quadros.py`: composicao das raias, contagens e avisos apresentados no quadro.
- `sistema-kanban/app/apresentacao/routes.py`: rotas protegidas de configuracao, raias e limites WIP.
- `sistema-kanban/app/templates/configuracoes_quadro.html`: lista de raias e formulario dos limites WIP.
- `sistema-kanban/app/templates/raia_formulario.html`: formulario reutilizado na criacao e edicao.
- `sistema-kanban/app/templates/raia_excluir.html`: confirmacao que identifica a raia.
- `sistema-kanban/app/templates/quadro_detalhes.html`: identificacao das raias, quantidade/limite por coluna e aviso WIP.
- `sistema-kanban/app/static/css/app.css`: estilos da configuracao e do aviso WIP.
- `sistema-kanban/README.md`: uso das raias e limites WIP.
- `Plano-de-Implementacao.md`: estado e registro da etapa.

## Decisoes e suposicoes

- A ordem das raias e interna, contigua e iniciada em zero. Novas raias sao anexadas ao fim; ao excluir uma raia livre, as posicoes posteriores sao compactadas na mesma transacao.
- O formulario segue o storyboard e permite editar o nome da raia. Nome vazio e rejeitado.
- A aplicacao verifica referencias em cartoes e historico antes da exclusao e tambem preserva a restricao do banco.
- Os tres limites WIP sao atualizados em uma unica transacao. Campo vazio persiste `NULL`; zero e um limite valido.
- A quantidade e calculada a partir da posicao atual dos cartoes. Quando o limite e nulo, o cabecalho mostra somente o nome da coluna. Quando configurado, apresenta `quantidade/limite` em um chip no canto; o aviso aparece quando `quantidade >= limite`, inclusive para `0/0`, sem impedir operacoes.

## Verificacoes do agente

- Compilacao dos modulos Python concluida.
- Criacao, edicao, listagem, exclusao e compactacao da ordem das raias verificadas com banco SQLite temporario.
- Limites vazio, zero e positivo foram persistidos; negativo, texto e decimal foram rejeitados sem gravacao.
- O quadro omitiu os dados WIP no cabecalho com limite nulo, apresentou `quantidade/limite` em um chip separado quando configurado e exibiu aviso no carregamento para limite atingido.
- Exclusao de raia vinculada a cartao foi rejeitada com mensagem controlada.
- Conta nao participante foi negada em todas as rotas novas, inclusive por URL direta e requisicao `POST`.
- `git diff --check` nao encontrou erros de espacos ou formatacao do patch.

## Roteiro de teste manual

Na pasta `08-Prototipo/sistema-kanban`:

```bash
source .venv/bin/activate
flask --app run.py init-db
python run.py
```

1. Entre com uma conta participante, abra um quadro e selecione `Configuracoes`.
2. Confirme o estado vazio das raias. Crie `Produto` e `Infraestrutura`; tente tambem salvar uma raia sem nome e confirme a mensagem de erro.
3. Edite `Infraestrutura` para `Operacoes`. Volte ao quadro e confirme que `Produto` e `Operacoes` estao identificadas.
4. Na configuracao, cancele uma exclusao e confirme que a raia permanece. Depois exclua `Produto` e confirme que `Operacoes` passa a ser a primeira raia.
5. Nos limites WIP, deixe `A Fazer` vazio, defina `Fazendo` como `0` e `Feito` como um inteiro positivo. Salve e confirme que `A Fazer` aparece sem dados WIP e que `0/0` e `0/valor` aparecem em chips no canto dos respectivos cabecalhos, separados dos titulos `Fazendo` e `Feito`.
6. Confirme que o chip `0/0` de `Fazendo` acompanha o aviso de limite atingido ou ultrapassado e informa que as operacoes continuam permitidas.
7. Teste separadamente limite negativo, texto e decimal. Confirme que cada valor invalido impede a gravacao e apresenta erro; depois restaure valores validos.
8. Recarregue a pagina, encerre a aplicacao com `Ctrl+C`, execute `python run.py` novamente e confirme que raias e limites permanecem.
9. A rejeicao de exclusao de raia ocupada depende de cartoes, implementados na Etapa 5. Se o banco ja possuir um cartao vinculado, tente excluir sua raia e confirme a mensagem de integridade; caso contrario, esta verificacao manual fica pendente ate a Etapa 5.
10. Com uma conta nao participante, tente abrir diretamente as URLs salvas do quadro e das configuracoes; confirme o redirecionamento para `/projetos` com mensagem controlada.

## Teste manual

Aprovado pelo usuario em 2026-06-21, apos os ajustes de apresentacao do limite WIP no cabecalho das colunas.

## Resultado

Etapa 4 concluida. A implementacao foi registrada no commit `e7bd1c8` (`etapa 4: implementar raias e limite wip`), sem pendencias.
