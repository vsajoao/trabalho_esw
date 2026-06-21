# Projeto de Interface

## 1. Objetivo e Escopo

Este documento apresenta o projeto de interface do Sistema Kanban para o Protótipo 1.0. A interface apoia cadastro, autenticação, seleção de projeto, gerenciamento de quadros, raias e cartões, movimentações, limite WIP e consulta de métricas de fluxo.

O projeto é representado por storyboards compostos por sequências de wireframes de baixa fidelidade. Cada sequência descreve um cenário de uso, as ações do usuário e a resposta esperada do sistema. As funcionalidades correspondentes estão detalhadas em [[04-Historias-de-Usuario/Historias-de-Usuario|Histórias de Usuário]], e as condições de qualidade em [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Não Funcionais]].

> **Limite do escopo:** o enunciado informa que um usuário pode participar de um ou mais projetos, mas não exige serviços para criar, atualizar ou excluir projetos. Por isso, a interface permite selecionar os projetos dos quais o usuário participa, sem acrescentar um CRUD de projetos.

## 2. Usuários Considerados

| Perfil | Uso principal da interface |
| --- | --- |
| Visitante | Criar uma conta e autenticar-se. |
| Usuário autenticado | Selecionar um projeto, acessar quadros e consultar as informações disponíveis. |
| Participante de projeto | Consultar raias e cartões e acompanhar prioridades, responsáveis, prazos e andamento. |
| Responsável por atividade | Atualizar e movimentar os cartões pelos quais é responsável. |
| Gestor ou organizador | Organizar quadros e raias, definir limites WIP e consultar métricas de fluxo. |

O uso previsto ocorre em navegador web moderno, principalmente em computadores operados por teclado, mouse ou touchpad.

## 3. Organização e Navegação

O fluxo geral da interface é:

1. O visitante cria uma conta ou o usuário cadastrado informa suas credenciais.
2. Depois da autenticação, o usuário seleciona um projeto do qual participa.
3. No projeto, o usuário consulta e gerencia os quadros disponíveis.
4. No quadro, o usuário trabalha com as colunas `A Fazer`, `Fazendo` e `Feito`, organizadas por raias.
5. A partir do quadro, o usuário gerencia cartões, configura raias e limites WIP ou acessa as métricas.

| Área | Elementos principais | Destinos disponíveis |
| --- | --- | --- |
| Acesso | Login, cadastro e mensagens de validação | Projetos |
| Projetos | Projetos dos quais o usuário participa | Quadros do projeto |
| Quadros | Lista, criação, edição e exclusão de quadros | Quadro Kanban |
| Quadro Kanban | Colunas, raias, cartões, WIP e ações de configuração | Cartão, configurações e métricas |
| Métricas | Período, cycle time, lead time, throughput e WIP | Retorno ao quadro |

## 4. Princípios e Decisões de Interface

- **Clareza:** ações ficam próximas ao elemento manipulado e usam a mesma terminologia dos requisitos.
- **Consistência:** criar, editar e excluir seguem padrões equivalentes para quadros, raias e cartões.
- **Feedback:** toda operação apresenta mensagem de sucesso, erro, confirmação ou aviso.
- **Legibilidade:** colunas, raias, cartões, prioridades, responsáveis, prazos e alertas WIP possuem rótulos textuais.
- **Uso de cores:** cores podem reforçar estados e prioridades, mas ícones, rótulos e contadores mantêm a informação compreensível sem cor.
- **Movimentação:** cartões podem ser arrastados com mouse ou touchpad e também movidos pela ação `Mover para`, adequada ao uso por teclado.
- **Limite WIP:** o cabeçalho de cada coluna apresenta a relação `quantidade/limite`; atingir ou ultrapassar o limite gera aviso, mas não bloqueia automaticamente a movimentação.
- **Confirmação de exclusão:** exclusões exigem confirmação para reduzir operações acidentais.
- **Decisão de projeto - cadastro:** como o enunciado não define os campos da conta, o Protótipo 1.0 utilizará nome, e-mail, senha e confirmação de senha.
- **Decisão de projeto - layout:** os wireframes representam uma interface web para telas de computador; adaptação específica para dispositivos móveis não integra o escopo do protótipo.

## 5. Storyboards e Wireframes

### 5.1 Storyboard 01 - Cadastro e Autenticação

**Ator:** visitante ou usuário cadastrado.

**Objetivo:** acessar o sistema com uma conta identificada.

**Precondição:** o sistema está disponível no navegador.

**Cenário principal:**

1. O visitante abre a tela de login e escolhe criar uma conta.
2. Informa nome, e-mail, senha e confirmação de senha.
3. O sistema valida os campos, registra a conta e apresenta confirmação.
4. O usuário informa credenciais válidas e acessa seus projetos.

**Fluxo alternativo:** dados obrigatórios ausentes ou credenciais inválidas mantêm o usuário na tela e produzem mensagem compreensível, sem expor dados sensíveis.

**Resultado:** o usuário autenticado visualiza os projetos dos quais participa.

**Requisitos relacionados:** HU01, HU02, RNF-USA-04, RNF-USA-05, RI-IU-04 e RI-IU-10.

![Sequência de wireframes do cadastro e da autenticação](wireframes/Storyboard-01-Acesso.png)

| Quadro | Descrição |
| --- | --- |
| 1. Login | Apresenta credenciais, entrada no sistema e caminho para cadastro. |
| 2. Cadastro | Reúne os dados mínimos da conta e identifica os campos obrigatórios. |
| 3. Validação | Mostra erro associado ao campo e mensagem geral compreensível. |
| 4. Projetos | Confirma a autenticação e apresenta somente projetos acessíveis ao usuário. |

### 5.2 Storyboard 02 - Seleção de Projeto e Gerenciamento de Quadros

**Ator:** usuário autenticado.

**Objetivo:** selecionar um projeto e criar, consultar, atualizar ou excluir um quadro.

**Precondição:** o usuário está autenticado e participa de pelo menos um projeto.

**Cenário principal:**

1. O usuário seleciona um projeto na tela inicial.
2. Consulta os quadros existentes e escolhe criar um quadro.
3. Informa ou altera o nome e a descrição do quadro e confirma a operação.
4. O sistema atualiza a lista e apresenta mensagem de sucesso.

**Fluxo alternativo:** a exclusão apresenta o quadro afetado e exige confirmação; cancelá-la mantém os dados inalterados.

**Resultado:** a relação de quadros reflete a operação confirmada.

**Requisitos relacionados:** HU03, RNF-USA-01, RNF-USA-02, RNF-USA-04, RI-IU-04 e RI-IU-08.

![Sequência de wireframes da seleção de projeto e do gerenciamento de quadros](wireframes/Storyboard-02-Quadros.png)

| Quadro | Descrição |
| --- | --- |
| 1. Projetos | Permite escolher um projeto do qual o usuário participa. |
| 2. Quadros | Exibe os quadros existentes e as ações de consultar, criar, editar e excluir. |
| 3. Formulário | Usa o mesmo formulário para criação e edição de quadro. |
| 4. Confirmação | Solicita confirmação para exclusão e apresenta o resultado da operação. |

### 5.3 Storyboard 03 - Gerenciamento de Raias e Limite WIP

**Ator:** gestor ou organizador do projeto.

**Objetivo:** organizar o quadro por raias e configurar o limite WIP das colunas.

**Precondição:** o usuário acessou um quadro do projeto.

**Cenário principal:**

1. O usuário abre as configurações do quadro.
2. Cria, consulta, altera ou exclui uma raia.
3. Define um número inteiro maior ou igual a zero como limite WIP de uma coluna.
4. O sistema salva a configuração e exibe o limite junto ao cabeçalho da coluna.

**Fluxo alternativo:** valor WIP inválido impede a confirmação e apresenta erro; excluir uma raia exige confirmação.

**Resultado:** as raias e os limites permanecem associados ao quadro e às respectivas colunas.

**Requisitos relacionados:** HU04, HU08, RNF-USA-03, RNF-USA-04, RI-IU-03, RI-IU-07 e RN-KAN-04.

![Sequência de wireframes do gerenciamento de raias e limite WIP](wireframes/Storyboard-03-Raias-WIP.png)

| Quadro | Descrição |
| --- | --- |
| 1. Quadro | Identifica as raias e mostra quantidade e limite em cada coluna. |
| 2. Raias | Reúne ações de criação, consulta, edição e exclusão. |
| 3. Limite WIP | Permite configurar o limite numérico da coluna selecionada. |
| 4. Aviso WIP | Mostra que o limite foi atingido ou ultrapassado sem bloquear a operação. |

### 5.4 Storyboard 04 - Gerenciamento de Cartões

**Ator:** participante do projeto ou responsável por atividade.

**Objetivo:** criar, consultar, atualizar ou excluir um cartão de atividade.

**Precondição:** o usuário acessou um quadro com pelo menos uma raia.

**Cenário principal:**

1. O usuário solicita um novo cartão na coluna e raia desejadas.
2. Informa identificador, nome, responsável, data limite para término, prioridade e descrição.
3. O sistema valida os campos, cria o cartão e apresenta confirmação.
4. O usuário abre o cartão para consultar ou editar seus dados.

**Fluxo alternativo:** a ausência de dados obrigatórios impede o salvamento; a exclusão exige confirmação.

**Resultado:** o quadro apresenta o cartão criado ou atualizado na posição correspondente.

**Requisitos relacionados:** HU05, RNF-USA-02, RNF-USA-04, RI-IU-01, RI-IU-05, RI-IU-08 e RI-IU-10.

![Sequência de wireframes do gerenciamento de cartões](wireframes/Storyboard-04-Cartoes.png)

| Quadro | Descrição |
| --- | --- |
| 1. Quadro | Disponibiliza a criação de cartão no contexto da coluna e da raia. |
| 2. Formulário | Apresenta todos os dados obrigatórios do cartão. |
| 3. Detalhes | Permite consultar e editar os dados com terminologia consistente. |
| 4. Exclusão | Exige confirmação e identifica o cartão que será excluído. |

### 5.5 Storyboard 05 - Movimentação de Cartões

**Ator:** participante do projeto ou responsável por atividade.

**Objetivo:** representar o progresso reorganizando um cartão entre colunas ou raias.

**Precondição:** existe um cartão no quadro e o usuário possui acesso ao projeto.

**Cenário principal:**

1. O usuário seleciona ou arrasta um cartão.
2. Escolhe a coluna e a raia de destino.
3. O sistema preserva os dados, atualiza a posição e registra a movimentação.
4. O quadro exibe o cartão no destino e apresenta mensagem de sucesso.

**Fluxo alternativo:** quando o destino atinge ou ultrapassa o limite WIP, o sistema apresenta um aviso e permite concluir a movimentação.

**Resultado:** o cartão permanece no novo destino e a movimentação pode subsidiar as métricas.

**Requisitos relacionados:** HU06, HU07, HU08, RNF-USA-03, RNF-CON-03, RI-IU-06, RI-IU-07 e RN-KAN-03.

![Sequência de wireframes da movimentação de cartões](wireframes/Storyboard-05-Movimentacao.png)

| Quadro | Descrição |
| --- | --- |
| 1. Seleção | Destaca o cartão escolhido e oferece arrastar ou `Mover para`. |
| 2. Destino | Permite indicar coluna e raia de destino de forma explícita. |
| 3. Resultado | Exibe o cartão na nova posição e confirma a movimentação. |
| 4. Limite WIP | Apresenta aviso textual, quantidade e limite, sem bloqueio automático. |

### 5.6 Storyboard 06 - Consulta de Métricas

**Ator:** usuário autenticado, especialmente gestor ou organizador.

**Objetivo:** consultar as métricas de fluxo do quadro.

**Precondição:** o usuário acessou um quadro e existem dados persistidos de cartões e movimentações.

**Cenário principal:**

1. O usuário abre a área de métricas a partir do quadro.
2. Define o período usado para consultar o throughput e os cartões concluídos.
3. O sistema calcula as métricas a partir dos dados persistidos e válidos.
4. A interface apresenta cycle time e lead time dos cartões, throughput do período e WIP atual.

**Resultado:** o usuário visualiza os valores e as definições empregadas no cálculo.

**Requisitos relacionados:** HU09, HU10, HU11, HU12, RNF-USA-01, RNF-CON-05, RI-IU-04 e RI-IU-09.

![Sequência de wireframes da consulta de métricas](wireframes/Storyboard-06-Metricas.png)

| Quadro | Descrição |
| --- | --- |
| 1. Acesso | Identifica o caminho entre o quadro e as métricas. |
| 2. Período | Permite informar o intervalo consultado e explica seu uso. |
| 3. Indicadores | Exibe throughput no período e quantidade atual em `Fazendo`. |
| 4. Tempos | Lista cycle time e lead time por cartão concluído. |

## 6. Definições Apresentadas na Interface

- **Cycle time:** período entre a primeira entrada do cartão em `Fazendo` e sua primeira entrada em `Feito`.
- **Lead time:** período entre a criação do cartão e sua primeira entrada em `Feito`.
- **Throughput:** quantidade de cartões distintos que entraram em `Feito` no período consultado.
- **Work-in-progress:** quantidade atual de cartões na coluna `Fazendo`.

As definições devem estar disponíveis como texto de ajuda no painel de métricas. Um cartão sem eventos suficientes para o cálculo deve ser identificado como `Sem dados suficientes`, em vez de receber valor estimado.

## 7. Padrões de Feedback

| Tipo | Aplicação | Exemplo textual |
| --- | --- | --- |
| Sucesso | Operação confirmada e persistida | `Cartão criado com sucesso.` |
| Erro de validação | Campo ausente ou valor inválido | `Informe os campos obrigatórios.` |
| Erro de acesso | Credenciais inválidas ou recurso não acessível | `Não foi possível concluir o acesso.` |
| Confirmação | Exclusão de quadro, raia ou cartão | `Esta ação excluirá o item selecionado. Deseja continuar?` |
| Aviso | Limite WIP atingido ou ultrapassado | `Limite WIP atingido: 3 de 3 cartões. A movimentação continua permitida.` |

Mensagens não devem incluir senhas, credenciais, detalhes internos da aplicação ou outros dados sensíveis.

## 8. Matriz de Rastreabilidade

| Requisito | Cobertura no projeto de interface |
| --- | --- |
| HU01 - Criar conta | Storyboard 01, quadros 2 e 3 |
| HU02 - Autenticar usuário | Storyboard 01, quadros 1, 3 e 4 |
| HU03 - Gerenciar quadros | Storyboard 02, quadros 2 a 4 |
| HU04 - Gerenciar raias | Storyboard 03, quadros 1 e 2 |
| HU05 - Gerenciar cartões | Storyboard 04, quadros 1 a 4 |
| HU06 - Mover entre colunas | Storyboard 05, quadros 1 a 4 |
| HU07 - Mover entre raias | Storyboard 05, quadros 1 a 4 |
| HU08 - Definir limite WIP | Storyboards 03 e 05 |
| HU09 - Consultar cycle time | Storyboard 06, quadro 4 |
| HU10 - Consultar lead time | Storyboard 06, quadro 4 |
| HU11 - Consultar throughput | Storyboard 06, quadros 2 e 3 |
| HU12 - Consultar work-in-progress | Storyboard 06, quadro 3 |
| Navegação clara | Seções 3 e 4; Storyboards 01, 02 e 06 |
| Estado do cartão, raias, colunas e WIP identificáveis | Storyboards 03 a 05 |
| Dados obrigatórios do cartão | Storyboard 04, quadros 2 e 3 |
| Feedback de sucesso, erro e aviso | Seção 7; Storyboards 01 a 05 |
| Informação não dependente exclusivamente de cor | Seção 4 e rótulos textuais de todos os wireframes |

## 9. Atendimento à Rubrica

| Critério | Evidência |
| --- | --- |
| Projeto composto por storyboards | Seção 5 contém seis storyboards. |
| Cada storyboard descreve cenário de uso | Cada subseção informa ator, objetivo, precondição, fluxo e resultado. |
| Cada storyboard contém sequência de wireframes | Cada storyboard possui quatro quadros numerados e descritos. |
| Cada wireframe é esboço simples de tela | Os desenhos empregam baixa fidelidade, formas básicas, rótulos e anotações essenciais. |

Os arquivos vetoriais editáveis e suas exportações estão catalogados em [[Storyboards-e-Wireframes|Storyboards e Wireframes]].
