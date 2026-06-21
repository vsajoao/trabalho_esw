---
title: Registro da Etapa 7
date: 2026-06-21
status: concluida
tags:
  - prototipo
  - implementacao
  - metricas
---

# Registro da Etapa 7 - Metricas

## Estado

Concluida.

## Arquivos alterados

- `08-Prototipo/Plano-de-Implementacao.md`
- `08-Prototipo/Registro-Etapa-7.md`
- `08-Prototipo/sistema-kanban/README.md`
- `08-Prototipo/sistema-kanban/app/apresentacao/routes.py`
- `08-Prototipo/sistema-kanban/app/repositorios/metricas.py`
- `08-Prototipo/sistema-kanban/app/servicos/metricas.py`
- `08-Prototipo/sistema-kanban/app/static/css/app.css`
- `08-Prototipo/sistema-kanban/app/templates/metricas_quadro.html`
- `08-Prototipo/sistema-kanban/app/templates/quadro_detalhes.html`

## Decisoes ou suposicoes

- A consulta inicial usa do primeiro dia do mes corrente ate a data corrente, ambos em UTC. O usuario pode substituir as duas datas.
- O periodo inclui integralmente a data inicial e a data final. A consulta usa o inicio da data inicial e o inicio do dia seguinte a data final como limite exclusivo.
- O periodo determina o throughput e os cartoes concluidos exibidos na tabela de tempos, conforme o Storyboard 06. O WIP representa sempre a posicao atual.
- A primeira entrada em uma coluna e obtida pelo menor `ocorrido_em` de um evento cujo destino seja essa coluna. Assim, o evento de criacao conta como entrada inicial.
- Cycle time e lead time sao exibidos em dias e `HH:MM:SS`, preservando a precisao em segundos dos instantes persistidos.
- Um cartao criado diretamente em `Feito` apresenta lead time calculado e cycle time como `Sem dados suficientes` quando nunca entrou em `Fazendo`.
- As metricas sao calculadas sob demanda e nenhuma tabela derivada foi criada.

## Verificacoes do agente

- Compilacao dos modulos Python e enumeracao das rotas Flask concluidas.
- Consulta verificada em SQLite na memoria com instantes controlados: cycle time de um dia, lead time de dois dias, throughput de dois cartoes e WIP atual de um cartao.
- Evento de criacao diretamente em `Feito` verificado como primeira entrada, com cycle time identificado como `Sem dados suficientes`.
- Instante `23:59:59` da data final verificado como incluido no periodo.
- Periodo invertido verificado como invalido sem executar os calculos.
- Pagina de metricas renderizada com os indicadores, a tabela de tempos e as quatro definicoes.
- Acesso de usuario nao participante verificado como negado por resposta controlada.
- `git diff --check` nao encontrou erros de espacos ou formatacao do patch.

## Roteiro de teste manual

Na pasta `08-Prototipo/sistema-kanban`:

```bash
source .venv/bin/activate
flask --app run.py init-db
python run.py
```

1. Entre com uma conta participante, abra um quadro e selecione `Metricas`.
2. Confirme que a pagina mostra data inicial, data final, throughput, work-in-progress, tabela de cycle time e lead time e as quatro definicoes utilizadas.
3. Informe uma data invalida pelo navegador, se ele permitir, e depois um periodo com a data inicial posterior a final. Confirme a rejeicao controlada sem valores calculados para o periodo invalido.
4. Crie um cartao em `A Fazer`, anote o instante, mova-o para `Fazendo`, anote o instante, e depois para `Feito`, anotando novamente. Consulte um periodo que inclua a primeira entrada em `Feito`.
5. Confira manualmente nesse cartao: cycle time entre a primeira entrada em `Fazendo` e a primeira entrada em `Feito`; lead time entre a criacao e a primeira entrada em `Feito`.
6. Mova o mesmo cartao para fora de `Feito` e de volta para `Feito`. Confirme que os tempos e o throughput continuam usando somente a primeira entrada em `Feito`.
7. Crie outro cartao diretamente em `Feito`. Confirme que ele conta no throughput, possui lead time e mostra `Sem dados suficientes` no cycle time.
8. Consulte um periodo que exclua as primeiras entradas em `Feito` desses cartoes e confirme throughput zero e tabela sem cartoes. Depois use exatamente as datas das entradas e confirme que os limites sao inclusivos.
9. Deixe um ou mais cartoes atualmente em `Fazendo` e confirme o WIP. Altere apenas o periodo e confirme que o WIP nao muda.
10. Recarregue a pagina e reinicie a aplicacao. Confirme que os valores continuam sendo obtidos dos dados persistidos.
11. Com uma conta nao participante, tente abrir diretamente a URL de metricas salva. Confirme o redirecionamento para `/projetos` e a mensagem controlada, sem exposicao do quadro.

## Resultado do teste manual

Aprovado pelo usuario em 2026-06-21, sem relato de falhas.

## Pendencias

Nenhuma na Etapa 7.

## Commit

`da50047` (`etapa 7: implementar metricas de fluxo`).
