# Documento de Visão e Escopo

## Introdução

Este documento apresenta a visão e o escopo do Sistema Kanban, um protótipo acadêmico destinado ao gerenciamento visual de atividades em projetos. O documento descreve o problema tratado, o posicionamento do produto, as partes interessadas, o ambiente de uso, as necessidades atendidas, as funcionalidades planejadas e os requisitos gerais do produto.

O escopo do Protótipo 1.0 compreende cadastro e autenticação de usuários, participação em projetos, gerenciamento de quadros, raias e cartões, movimentação de cartões, controle de limite de trabalho em progresso e consulta de métricas de fluxo.

## Posicionamento

### Declaração do Problema

| Elemento | Descrição |
| --- | --- |
| O problema de | Acompanhar atividades, responsáveis, prazos, prioridades e andamento do trabalho quando essas informações estão dispersas em planilhas, conversas ou documentos separados. |
| Afeta | Participantes de projetos, responsáveis por atividades e gestores ou organizadores do trabalho. |
| Cujo impacto é | Dificuldade para visualizar o fluxo de trabalho, identificar gargalos, controlar o excesso de atividades em andamento e acompanhar o desempenho do projeto. |
| Uma solução bem-sucedida seria | Centralizar projetos, quadros, raias e cartões em um sistema Kanban que permita controlar o fluxo de trabalho e consultar métricas de acompanhamento. |

### Declaração de Posicionamento do Produto

| Elemento | Descrição |
| --- | --- |
| Para | Equipes acadêmicas ou profissionais que precisam organizar e acompanhar atividades de projetos. |
| Que | Necessitam visualizar o fluxo de trabalho, distribuir responsabilidades, acompanhar prazos e identificar gargalos. |
| O Sistema Kanban | É uma aplicação web de gerenciamento visual de atividades. |
| Que | Centraliza quadros, raias e cartões, controla limites de trabalho em progresso e apresenta métricas de fluxo. |
| Diferentemente de | Controles dispersos em planilhas, conversas e documentos, ou ferramentas comerciais com recursos além dos necessários ao contexto acadêmico. |
| Nosso produto | Concentra-se nas funcionalidades essenciais do método Kanban, na simplicidade de uso e na aderência aos requisitos do trabalho prático de Engenharia de Software. |

## Descrição das Partes Interessadas

### Resumo das Partes Interessadas

| Parte interessada | Descrição | Responsabilidades em relação ao sistema |
| --- | --- | --- |
| Usuário autenticado | Pessoa cadastrada que acessa as funcionalidades protegidas do sistema. | Manter suas informações de acesso e utilizar somente os projetos dos quais participa. |
| Participante de projeto | Usuário que acompanha o trabalho organizado em um ou mais projetos. | Consultar quadros, raias e cartões, observar prioridades e acompanhar o andamento das atividades. |
| Responsável por atividade | Participante ao qual um cartão de atividade está atribuído. | Manter atualizadas as informações do cartão e movimentá-lo de acordo com o progresso do trabalho. |
| Gestor ou organizador do projeto | Participante responsável por estruturar e acompanhar o fluxo de trabalho. | Organizar quadros e raias, controlar limites WIP e utilizar as métricas para identificar gargalos. |
| Avaliador acadêmico | Responsável por avaliar o protótipo e os artefatos produzidos. | Verificar a aderência da solução ao enunciado e aos critérios de avaliação do trabalho. |

### Ambiente do Usuário

Os usuários devem acessar o sistema por meio de um navegador web moderno, principalmente em computadores utilizados em ambientes de estudo ou trabalho colaborativo. O uso esperado é frequente durante o ciclo das atividades para consultar quadros, criar ou atualizar cartões, verificar responsáveis e prazos, movimentar itens e analisar o fluxo de trabalho.

O ambiente envolve projetos com atividades organizadas em quadros, colunas e raias. A duração e a quantidade de atividades podem variar entre projetos. Como suposição de projeto, considera-se um volume de dados compatível com a demonstração acadêmica do protótipo, sem necessidade de integração obrigatória com sistemas externos ou dispositivos especializados.

## Visão Geral do Produto

### Necessidades e Funcionalidades

| Necessidade | Prioridade | Funcionalidades | Versão planejada |
| --- | --- | --- | --- |
| Acessar o sistema de forma identificada | Alta | Criar conta de usuário e autenticar-se antes de acessar as funcionalidades principais. | Protótipo 1.0 |
| Participar e acompanhar projetos | Alta | Permitir que cada usuário autenticado acesse um ou mais projetos dos quais participa. | Protótipo 1.0 |
| Estruturar o fluxo de trabalho | Alta | Criar, consultar, atualizar e excluir quadros e raias; manter em cada quadro as colunas `A Fazer`, `Fazendo` e `Feito`. | Protótipo 1.0 |
| Registrar e manter atividades | Alta | Criar, consultar, atualizar e excluir cartões contendo identificador, nome, responsável, data limite para término, prioridade e descrição. | Protótipo 1.0 |
| Representar o progresso das atividades | Alta | Mover cartões entre as colunas do quadro e entre suas raias, preservando as demais informações. | Protótipo 1.0 |
| Controlar o trabalho em progresso | Alta | Estabelecer e acompanhar o número máximo de cartões por coluna por meio do limite WIP. | Protótipo 1.0 |
| Avaliar o fluxo de trabalho | Alta | Calcular e apresentar cycle time, lead time, throughput e work-in-progress. | Protótipo 1.0 |

### Solução Proposta

O Sistema Kanban será uma aplicação web composta por uma interface para interação com projetos, quadros, raias, colunas e cartões; um mecanismo de autenticação e controle de acesso; regras de negócio para movimentações, limites WIP e métricas; e uma camada de armazenamento responsável pela persistência dos dados.

O fluxo principal começa com o cadastro ou a autenticação do usuário. Após o acesso, o usuário seleciona um projeto e um quadro, gerencia as atividades nas colunas `A Fazer`, `Fazendo` e `Feito` e utiliza raias para separar grupos de trabalho. O histórico das atividades e movimentações fornece os dados necessários ao cálculo das métricas de fluxo.

## Outros Requisitos do Produto

| Requisito | Prioridade | Versão planejada |
| --- | --- | --- |
| Usabilidade: apresentar navegação clara e permitir a identificação rápida do estado de quadros, raias, colunas e cartões. | Alta | Protótipo 1.0 |
| Segurança: exigir autenticação e restringir o acesso aos projetos dos quais o usuário participa. | Alta | Protótipo 1.0 |
| Confiabilidade e integridade: preservar os dados e manter consistência nas operações e movimentações. | Alta | Protótipo 1.0 |
| Desempenho: responder às operações comuns sem atraso perceptível no volume de dados previsto para o ambiente acadêmico. | Alta | Protótipo 1.0 |
| Compatibilidade: funcionar em navegador web moderno e em telas de computador usadas em ambientes de estudo ou trabalho. | Alta | Protótipo 1.0 |
| Manutenibilidade: separar de forma compreensível interface, regras de negócio e armazenamento. | Alta | Protótipo 1.0 |
| Restrições de projeto: manter as colunas e os dados de cartão obrigatórios e integrar apresentação, negócio e persistência. | Alta | Protótipo 1.0 |
| Conformidade e licenciamento: adotar boas práticas de desenvolvimento web e componentes compatíveis com distribuição acadêmica. | Alta | Protótipo 1.0 |
| Documentação: manter artefatos de requisitos, arquitetura, interface, banco de dados, infraestrutura, execução e teste do protótipo. | Alta | Protótipo 1.0 |
