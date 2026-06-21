# Histórias de Usuário

## Objetivo

Este documento apresenta as histórias de usuário do sistema Kanban. As histórias descrevem as funcionalidades do ponto de vista dos usuários finais e seguem o modelo:

**Como** tipo de usuário, **eu quero** realizar uma ação, **para** alcançar um benefício.

## Histórias

### HU01 - Criar Conta

Como visitante, eu quero criar uma conta de usuário, para acessar o sistema Kanban com uma identificação própria.

**Critérios de aceitação:**

- O visitante consegue informar os dados necessários para criar a conta.
- O sistema registra a nova conta quando os dados obrigatórios são válidos.
- O sistema impede a criação da conta quando faltam dados obrigatórios.

### HU02 - Autenticar Usuário

Como usuário cadastrado, eu quero fazer login no sistema, para acessar meus projetos e quadros Kanban.

**Critérios de aceitação:**

- O usuário cadastrado consegue informar suas credenciais de acesso.
- O sistema libera o acesso quando as credenciais são válidas.
- O sistema nega o acesso quando as credenciais são inválidas.

### HU03 - Gerenciar Quadros

Como usuário autenticado, eu quero criar, consultar, atualizar e excluir quadros, para organizar meus projetos pelo método Kanban.

**Critérios de aceitação:**

- O usuário consegue criar um quadro com as informações necessárias.
- O usuário consegue visualizar os quadros existentes.
- O usuário consegue alterar as informações de um quadro.
- O usuário consegue excluir um quadro quando ele não for mais necessário.

### HU04 - Gerenciar Raias

Como usuário autenticado, eu quero criar, consultar, atualizar e excluir raias, para separar fluxos de trabalho dentro de um quadro.

**Critérios de aceitação:**

- O usuário consegue criar raias dentro de um quadro.
- O usuário consegue visualizar as raias existentes no quadro.
- O usuário consegue alterar as informações de uma raia.
- O usuário consegue excluir uma raia quando ela não for mais necessária.

### HU05 - Gerenciar Cartões de Atividade

Como usuário autenticado, eu quero criar, consultar, atualizar e excluir cartões de atividade, para controlar as tarefas do projeto.

**Critérios de aceitação:**

- O usuário consegue criar um cartão informando identificador, nome, responsável, data limite para término, prioridade e descrição.
- O usuário consegue visualizar os cartões existentes no quadro.
- O usuário consegue alterar as informações de um cartão.
- O usuário consegue excluir um cartão quando ele não for mais necessário.

### HU06 - Mover Cartões entre Colunas

Como usuário autenticado, eu quero mover cartões entre as colunas `A Fazer`, `Fazendo` e `Feito`, para representar o progresso das atividades.

**Critérios de aceitação:**

- O usuário consegue mover um cartão da coluna `A Fazer` para `Fazendo`.
- O usuário consegue mover um cartão da coluna `Fazendo` para `Feito`.
- O sistema atualiza a posição do cartão após a movimentação.
- O quadro exibe o cartão na nova coluna após a mudança.

### HU07 - Mover Cartões entre Raias

Como usuário autenticado, eu quero mover cartões entre raias, para reorganizar as atividades por fluxo, categoria ou grupo de trabalho.

**Critérios de aceitação:**

- O usuário consegue selecionar um cartão existente.
- O usuário consegue mover o cartão para outra raia do mesmo quadro.
- O sistema mantém as demais informações do cartão após a movimentação.
- O quadro exibe o cartão na nova raia após a mudança.

### HU08 - Definir Limite WIP

Como gestor ou organizador do projeto, eu quero definir um limite WIP por coluna, para controlar a quantidade de trabalho em progresso.

**Critérios de aceitação:**

- O gestor consegue definir um limite máximo de cartões para uma coluna.
- O sistema armazena o limite WIP definido.
- O sistema permite consultar o limite WIP configurado para cada coluna.
- O sistema indica quando a quantidade de cartões da coluna atinge ou ultrapassa o limite definido.

### HU09 - Consultar Cycle Time

Como usuário autenticado, eu quero consultar o cycle time das atividades, para entender quanto tempo os cartões levam enquanto estão em execução.

**Critérios de aceitação:**

- O sistema calcula o cycle time com base no período em que o cartão permanece em andamento.
- O usuário consegue visualizar o cycle time de forma clara.
- O cálculo é atualizado quando a movimentação do cartão altera os dados usados na métrica.

### HU10 - Consultar Lead Time

Como usuário autenticado, eu quero consultar o lead time das atividades, para entender o tempo total entre a criação e a conclusão dos cartões.

**Critérios de aceitação:**

- O sistema calcula o lead time com base no período entre a criação e a conclusão do cartão.
- O usuário consegue visualizar o lead time de forma clara.
- O cálculo é atualizado quando um cartão é concluído.

### HU11 - Consultar Throughput

Como usuário autenticado, eu quero consultar o throughput do quadro, para saber quantos cartões foram concluídos em um período.

**Critérios de aceitação:**

- O sistema identifica os cartões concluídos.
- O sistema calcula a quantidade de cartões finalizados no período analisado.
- O usuário consegue visualizar o throughput de forma clara.

### HU12 - Consultar Work-in-Progress

Como usuário autenticado, eu quero consultar o work-in-progress do quadro, para saber quantos cartões estão em execução.

**Critérios de aceitação:**

- O sistema identifica os cartões que estão na coluna `Fazendo`.
- O sistema calcula a quantidade atual de cartões na coluna `Fazendo`.
- O usuário consegue visualizar o work-in-progress de forma clara.

## Cobertura dos Requisitos Funcionais

| Requisito funcional | História relacionada |
| --- | --- |
| Criar conta de usuário | HU01 |
| Autenticar usuário | HU02 |
| Criar, consultar, atualizar e excluir quadro | HU03 |
| Criar, consultar, atualizar e excluir raia | HU04 |
| Criar, consultar, atualizar e excluir cartão de atividade | HU05 |
| Mover cartão entre colunas | HU06 |
| Mover cartão entre raias | HU07 |
| Estabelecer limite WIP por coluna | HU08 |
| Calcular cycle time | HU09 |
| Calcular lead time | HU10 |
| Calcular throughput | HU11 |
| Calcular work-in-progress | HU12 |
