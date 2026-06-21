---
title: Registro da Etapa 6
date: 2026-06-21
status: concluida
tags:
  - prototipo
  - implementacao
  - movimentacao
---

# Registro da Etapa 6 - Movimentacao e Historico

## Estado

Concluida.

## Arquivos alterados

- `08-Prototipo/Plano-de-Implementacao.md`
- `08-Prototipo/Registro-Etapa-6.md`
- `08-Prototipo/sistema-kanban/README.md`
- `08-Prototipo/sistema-kanban/app/apresentacao/routes.py`
- `08-Prototipo/sistema-kanban/app/repositorios/cartoes.py`
- `08-Prototipo/sistema-kanban/app/servicos/cartoes.py`
- `08-Prototipo/sistema-kanban/app/static/css/app.css`
- `08-Prototipo/sistema-kanban/app/static/js/movimentacao.js`
- `08-Prototipo/sistema-kanban/app/templates/base.html`
- `08-Prototipo/sistema-kanban/app/templates/cartao_detalhes.html`
- `08-Prototipo/sistema-kanban/app/templates/quadro_detalhes.html`

## Decisoes ou suposicoes

- A acao `Mover para` fica nos detalhes do cartao e permite selecionar explicitamente a coluna e a raia. Ela funciona com teclado e sem JavaScript.
- O drag-and-drop e uma melhoria progressiva do quadro e envia o mesmo formulario ao mesmo endpoint `POST` usado pela acao acessivel.
- O movimento para a posicao atual e rejeitado porque nao altera coluna nem raia.
- A atualizacao da posicao, do instante de alteracao e a insercao do evento `movimentacao` ocorrem na mesma transacao.
- O evento registra origens e destinos completos, usuario autenticado e instante UTC gerado pelo SQLite.
- O aviso textual de limite WIP e apresentado depois do movimento. Ao recarregar, o chip do cabecalho continua mostrando quantidade, limite e estado atingido sem bloquear o movimento.

## Verificacoes do agente

- Compilacao dos modulos Python e enumeracao das rotas Flask concluidas.
- Movimento entre coluna e raia verificado em SQLite na memoria, preservando nome, descricao e demais dados do cartao.
- Evento `movimentacao` verificado com origens, destinos, usuario e instante completos.
- Destino igual a posicao atual e acesso por usuario nao participante foram rejeitados sem novo evento.
- Falha simulada ao inserir o historico confirmou rollback da posicao e ausencia de atualizacao parcial.
- Aviso WIP foi verificado ao atingir o limite, sem desfazer o movimento.
- Formulario `Mover para` foi renderizado e a rota de movimento confirmou redirecionamento apos sucesso.
- `git diff --check` nao encontrou erros de espacos ou formatacao do patch.

## Roteiro de teste manual

Na pasta `08-Prototipo/sistema-kanban`:

```bash
source .venv/bin/activate
flask --app run.py init-db
python run.py
```

1. Entre com uma conta participante e abra um quadro com pelo menos duas raias e um cartao em `A Fazer`.
2. Abra o cartao, use `Mover para`, selecione `Fazendo` e outra raia e confirme. Verifique a mensagem de sucesso e o cartao no destino.
3. Consulte o cartao e confirme que identificador, nome, responsavel, data limite, prioridade e descricao nao mudaram.
4. Mova o cartao de `Fazendo` para `Feito`, depois de `Feito` para `A Fazer`, e mova tambem apenas entre raias na mesma coluna.
5. Tente enviar `Mover para` mantendo a coluna e a raia atuais. Confirme a rejeicao e que a posicao permaneceu igual.
6. No quadro, arraste um cartao para outra celula. Confirme a mensagem de sucesso e a nova posicao. Depois desative o JavaScript do navegador e confirme que o formulario `Mover para` continua funcionando.
7. Configure limite WIP `1` em uma coluna e mova um cartao para que a quantidade atinja ou ultrapasse esse limite. Confirme o aviso textual, o movimento concluido e o chip WIP atualizado.
8. Recarregue a pagina, reinicie a aplicacao e confirme que todas as posicoes permanecem e que o aviso WIP continua identificavel no cabecalho.
9. Com uma conta nao participante, tente enviar diretamente uma requisicao de movimento por uma URL salva. Confirme o redirecionamento para `/projetos`, a mensagem controlada e a ausencia de alteracao.

## Resultado do teste manual

Aprovado pelo usuario em 2026-06-21, sem relato de falhas.

## Pendencias

Nenhuma na Etapa 6.

## Commit

`466fa38` (`etapa 6: implementar movimentacao e historico`).
