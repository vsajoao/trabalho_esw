# Escopo do Prototipo

## Objetivo

Construir um prototipo funcional do sistema Kanban para demonstrar os servicos exigidos.

## Funcionalidades Incluidas

- [x] Cadastro e autenticacao de usuario
- [x] CRUD de quadro
- [x] CRUD de raia
- [x] CRUD de cartao
- [x] Movimentacao de cartao entre colunas
- [x] Movimentacao de cartao entre raias
- [x] Definicao de limite WIP
- [x] Calculo de cycle time, lead time, throughput e work-in-progress

## Fora de Escopo Inicial

- CRUD de projetos na interface; projetos e participacoes sao preparados por comandos administrativos.
- Papeis distintos entre participantes.
- API REST publica e cliente SPA.
- Aplicativo movel ou responsividade especifica para telas pequenas.
- Bloqueio de operacoes ao atingir o limite WIP; o prototipo apresenta aviso.

## Criterios de Conclusao

- [x] Prototipo executavel conforme [[08-Prototipo/Referencia-do-Codigo|Referencia do Codigo]].
- [x] Apresentacao, regras de negocio e armazenamento SQLite integrados.
- [x] Dados persistidos apos reinicializacao.
- [x] Servicos cobertos pelos [[08-Prototipo/Cenarios-de-Teste-do-Sistema|Cenarios de Teste do Sistema]].
- [x] CT01 a CT06 aprovados em sequencia na validacao final da Etapa 10.
