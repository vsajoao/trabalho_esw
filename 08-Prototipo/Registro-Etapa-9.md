---
title: Registro da Etapa 9
date: 2026-06-21
status: concluida
tags:
  - prototipo
  - implementacao
  - qualidade
  - desempenho
---

# Registro da Etapa 9 - Qualidade e Carga Manual

## Estado

Concluida.

## Arquivos alterados

- `08-Prototipo/Plano-de-Implementacao.md`
- `08-Prototipo/Registro-Etapa-9.md`
- `08-Prototipo/sistema-kanban/README.md`
- `08-Prototipo/sistema-kanban/app/comandos.py`
- `08-Prototipo/sistema-kanban/app/repositorios/administracao.py`
- `08-Prototipo/sistema-kanban/app/servicos/administracao.py`

## Decisoes ou suposicoes

- O comando administrativo `carga-demo` gera por padrao 300 cartoes, 1.000 movimentacoes e cinco contas participantes.
- As opcoes aceitam de 1 a 300 cartoes e de 0 a 1.000 movimentacoes, sem ultrapassar a carga definida para esta etapa.
- Projeto, quadro, descricoes, identificadores e contas usam marcadores exclusivos da Etapa 9. Os e-mails reservados terminam em `@example.invalid`.
- A repeticao preserva outros dados e substitui somente o quadro reservado da carga; as cinco contas e o projeto sao reutilizados.
- A senha comum das contas e solicitada com entrada oculta e tem seu hash renovado a cada execucao.
- Cartoes, eventos iniciais e movimentacoes sao gravados em uma unica transacao. Cada movimento preserva os dados do cartao e atualiza sua posicao final.
- Os indices previstos no projeto fisico ja cobrem as consultas do quadro e das metricas; nenhum indice adicional foi necessario.

## Verificacoes do agente

- Compilacao dos modulos Python sem erros.
- Criacao da carga maxima em banco SQLite temporario, sem incluir o arquivo no repositorio.
- Conferencia da repeticao do comando, das contagens persistidas e das consultas do quadro e das metricas.
- Revisao dos indices `idx_cartoes_posicao`, `idx_historico_cartao_tempo` e `idx_historico_destino_tempo` em relacao as consultas executadas.
- `git diff --check` sem erros de espacos ou formatacao do patch.

## Roteiro de teste manual

Na pasta `08-Prototipo/sistema-kanban`, com a aplicacao parada:

```bash
source .venv/bin/activate
flask --app run.py init-db
flask --app run.py carga-demo
python run.py
```

Informe e guarde uma senha comum para as cinco contas. Registre navegador, versao, processador, memoria, sistema operacional e se o banco esta em disco local.

1. Entre com `carga.etapa9.usuario1@example.invalid`, abra o projeto e o quadro `[CARGA ETAPA 9]`. Meça do inicio da requisicao ate a pagina carregada; o quadro com 300 cartoes deve concluir em ate 3 segundos.
2. Abra `Metricas`, mantenha um periodo que inclua os ultimos sete dias e meça a consulta; os dados com 1.000 movimentacoes devem concluir em ate 3 segundos.
3. Execute pelo menos 20 operacoes comuns entre login, consultas, criacao, edicao, movimentacao e exclusao. Registre cada tempo; pelo menos 19 devem concluir em ate 2 segundos.
4. Abra cinco perfis ou sessoes privadas independentes, autentique uma conta reservada em cada sessao e realize consultas e movimentacoes. Confirme mensagens corretas, persistencia e ausencia de atualizacao parcial.
5. Recarregue o quadro, encerre a aplicacao com `Ctrl+C`, inicie novamente com `python run.py` e confira se as operacoes confirmadas permanecem.
6. Pare a aplicacao, repita `flask --app run.py carga-demo` com a mesma senha e confirme que existe um unico quadro reservado com 300 cartoes, sem alteracao dos demais dados demonstrativos.

Registre os 20 tempos, o tempo do quadro, o tempo das metricas e qualquer falha observada antes de aprovar a etapa.

## Resultado do teste manual

Aprovado pelo usuario em 2026-06-21, sem relato de falhas.

## Pendencias

Nenhuma na Etapa 9.

## Commit

`350b331` (`etapa 9: validar qualidade e carga demonstrativa`).
