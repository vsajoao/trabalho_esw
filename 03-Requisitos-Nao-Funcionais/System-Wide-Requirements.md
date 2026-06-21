# Especificação de Requisitos do Sistema como um Todo

## Introdução

Este documento especifica requisitos abrangentes do Sistema Kanban que orientam o desenvolvimento e a avaliação do Protótipo 1.0. São descritas qualidades do sistema, interfaces, regras de negócio, restrições, aspectos de conformidade e necessidades de documentação aplicáveis ao produto como um todo.

As funcionalidades disponibilizadas aos usuários estão definidas nas histórias de usuário. Os requisitos deste documento complementam essas histórias com condições de qualidade e comportamento que devem ser observadas em toda a solução.

## Requisitos Funcionais Abrangentes

Não foram identificados serviços funcionais complementares além dos descritos nas histórias de usuário. Cadastro, autenticação, participação em projetos, gerenciamento de quadros, raias e cartões, movimentações, limite WIP e métricas de fluxo já possuem histórias correspondentes.

As regras apresentadas neste documento não criam novos serviços. Elas definem restrições e comportamentos transversais aplicáveis às funcionalidades existentes.

## Qualidades do Sistema

### Usabilidade

- **RNF-USA-01:** o sistema deve apresentar navegação clara entre projetos, quadros, raias, colunas, cartões e métricas.
- **RNF-USA-02:** as ações de criar, consultar, atualizar, excluir e mover itens devem estar identificadas na área relacionada ao elemento manipulado.
- **RNF-USA-03:** o estado de cada cartão no fluxo Kanban e o limite WIP de cada coluna devem ser visualmente identificáveis.
- **RNF-USA-04:** toda operação deve apresentar uma mensagem compreensível de sucesso, erro ou aviso.
- **RNF-USA-05:** um usuário deve conseguir autenticar-se, acessar um quadro, criar um cartão e movimentá-lo utilizando apenas os elementos e instruções apresentados pela interface.

### Confiabilidade

- **RNF-CON-01:** toda operação confirmada como concluída deve permanecer registrada após o recarregamento da aplicação e uma reinicialização controlada.
- **RNF-CON-02:** uma operação rejeitada ou interrompida não deve produzir atualização parcial nos dados envolvidos.
- **RNF-CON-03:** movimentações devem preservar os dados do cartão, atualizar sua posição e registrar as informações necessárias ao cálculo das métricas.
- **RNF-CON-04:** limites WIP devem permanecer associados às respectivas colunas.
- **RNF-CON-05:** as métricas devem ser calculadas exclusivamente a partir de dados persistidos e válidos.

Não é exigida disponibilidade contínua para o protótipo acadêmico. A recuperação prevista consiste em reiniciar a aplicação e reutilizar os dados previamente persistidos sem perda de operações confirmadas.

### Desempenho

As metas devem ser verificadas no ambiente de demonstração documentado para o Protótipo 1.0.

- **RNF-DES-01:** pelo menos 95% das operações comuns de autenticação, consulta, criação, atualização, exclusão e movimentação devem concluir em até 2 segundos.
- **RNF-DES-02:** um quadro com até 300 cartões deve ser carregado em até 3 segundos.
- **RNF-DES-03:** o cálculo das métricas com base em até 1.000 registros de movimentação deve concluir em até 3 segundos.
- **RNF-DES-04:** o sistema deve manter suas funcionalidades corretas com pelo menos cinco sessões de usuário autenticadas simultaneamente.

### Suportabilidade

- **RNF-SUP-01:** a implementação deve separar de forma compreensível apresentação, regras de negócio e armazenamento.
- **RNF-SUP-02:** autenticação, movimentação de cartões, controle de WIP e cálculo de métricas devem possuir responsabilidades claramente separadas.
- **RNF-SUP-03:** o sistema deve funcionar nas versões estáveis atuais de navegadores baseados em Chromium e do Mozilla Firefox.
- **RNF-SUP-04:** parâmetros dependentes do ambiente, como endereços, portas e credenciais de serviços, devem ser configuráveis sem alteração do código-fonte.
- **RNF-SUP-05:** a instalação e a execução devem estar descritas na documentação técnica do protótipo.

### Segurança

- **RNF-SEG-01:** somente usuários autenticados devem acessar projetos, quadros, raias, cartões e métricas.
- **RNF-SEG-02:** cada usuário deve acessar somente os projetos dos quais participa.
- **RNF-SEG-03:** senhas não devem ser armazenadas nem exibidas em texto simples.
- **RNF-SEG-04:** mensagens de falha de autenticação não devem revelar senhas ou outros dados sensíveis.
- **RNF-SEG-05:** o encerramento da sessão deve impedir novos acessos às funcionalidades protegidas até uma nova autenticação.

## Interfaces do Sistema

### Interfaces com o Usuário

#### Aparência

- **RI-IU-01:** a interface deve empregar apresentação visual simples, com legibilidade adequada e destaque para colunas, cartões, prioridades, responsáveis, prazos e alertas WIP.
- **RI-IU-02:** cores podem reforçar estados e prioridades, mas nenhuma informação obrigatória deve depender exclusivamente de cor.

#### Requisitos de Layout e Navegação

- **RI-IU-03:** o quadro deve apresentar as colunas `A Fazer`, `Fazendo` e `Feito` e permitir identificar as raias existentes.
- **RI-IU-04:** cadastro, autenticação, seleção de projeto, acesso ao quadro e consulta de métricas devem possuir caminhos de navegação identificáveis.
- **RI-IU-05:** formulários de cartão devem permitir informar identificador, nome, responsável, data limite para término, prioridade e descrição.
- **RI-IU-06:** a interface deve permitir mover cartões entre colunas e raias por uma interação compreensível e informar o resultado da movimentação.
- **RI-IU-07:** o limite WIP deve ser apresentado junto à coluna correspondente e gerar aviso quando for atingido ou ultrapassado.

#### Consistência

- **RI-IU-08:** ações equivalentes devem manter terminologia, posicionamento e comportamento consistentes nas diferentes telas.
- **RI-IU-09:** os termos `A Fazer`, `Fazendo`, `Feito`, raia, cartão, limite WIP e métricas devem ser usados de forma uniforme.
- **RI-IU-10:** mensagens de sucesso, erro e aviso devem seguir um padrão visual e textual comum.

#### Personalização e Customização

O Protótipo 1.0 não exige temas, layouts personalizados ou preferências visuais configuráveis. O conteúdo apresentado deve variar somente conforme o usuário autenticado, os projetos dos quais participa e os dados cadastrados.

### Interfaces com Sistemas Externos ou Dispositivos

#### Interfaces de Software

- **RI-SW-01:** a aplicação deve utilizar uma camada de armazenamento para persistir usuários, projetos, quadros, raias, colunas, cartões, limites WIP e movimentações.
- **RI-SW-02:** o acesso ao armazenamento deve ocorrer por uma interface interna, sem acoplamento direto da interface do usuário ao mecanismo de persistência.

Não há integração obrigatória com serviços de terceiros no Protótipo 1.0. A tecnologia e o protocolo específicos do armazenamento serão definidos na arquitetura e na implementação.

#### Interfaces de Hardware

Não há requisito de integração com hardware especializado. O sistema deve aceitar interação por dispositivos comuns de um computador, como teclado, mouse ou touchpad, e apresentar seu conteúdo em uma tela compatível com navegador web moderno.

#### Interfaces de Comunicação

- **RI-COM-01:** a comunicação entre navegador e aplicação deve utilizar HTTP no ambiente local de demonstração ou HTTPS quando o sistema for implantado em ambiente de produção.
- **RI-COM-02:** endereços e portas de comunicação devem ser configuráveis conforme o ambiente de execução.
- **RI-COM-03:** credenciais e dados sensíveis não devem ser incluídos em endereços de navegação ou mensagens de erro.

## Regras de Negócio

### Acesso e Participação

#### RN-ACE-01 - Autenticação obrigatória

Se uma pessoa não possuir uma sessão autenticada válida, o sistema deve impedir seu acesso a projetos, quadros, raias, cartões e métricas.

#### RN-ACE-02 - Acesso por participação

Se um usuário autenticado não participar de um projeto, o sistema deve impedir o acesso aos dados desse projeto.

### Estrutura Kanban

#### RN-KAN-01 - Colunas obrigatórias

Todo quadro deve conter as colunas `A Fazer`, `Fazendo` e `Feito`.

#### RN-KAN-02 - Informações obrigatórias do cartão

Todo cartão deve possuir identificador, nome, responsável, data limite para término, prioridade e descrição.

#### RN-KAN-03 - Integridade da movimentação

Quando um cartão for movido entre colunas ou raias, o sistema deve preservar seus demais dados, atualizar sua posição e registrar a movimentação.

#### RN-KAN-04 - Limite WIP por coluna

O limite WIP deve ser um número inteiro maior ou igual a zero associado a uma coluna. Quando a quantidade de cartões atingir ou ultrapassar esse limite, o sistema deve apresentar um aviso. O Protótipo 1.0 não exige o bloqueio automático da movimentação.

### Métricas de Fluxo

#### RN-MET-01 - Cycle time

O cycle time de um cartão deve corresponder ao tempo decorrido entre sua primeira entrada na coluna `Fazendo` e sua primeira entrada na coluna `Feito`.

#### RN-MET-02 - Lead time

O lead time de um cartão deve corresponder ao tempo decorrido entre sua criação e sua primeira entrada na coluna `Feito`.

#### RN-MET-03 - Throughput

O throughput deve corresponder à quantidade de cartões distintos que entraram na coluna `Feito` durante o período consultado.

#### RN-MET-04 - Work-in-progress

O work-in-progress deve corresponder à quantidade atual de cartões na coluna `Fazendo` do quadro consultado.

## Restrições do Sistema

- **RS-01:** o sistema deve ser desenvolvido como uma aplicação web.
- **RS-02:** o Protótipo 1.0 deve permanecer limitado às funcionalidades relacionadas ao gerenciamento Kanban definido no enunciado.
- **RS-03:** quadros e cartões devem respeitar a estrutura e as informações obrigatórias definidas nas regras de negócio.
- **RS-04:** o sistema deve possuir armazenamento persistente e manter separação entre apresentação, regras de negócio e persistência.
- **RS-05:** a solução deve ser executável no ambiente acadêmico de demonstração documentado.
- **RS-06:** nenhuma linguagem, framework ou tecnologia de banco de dados é imposta por este documento.

## Conformidade do Sistema

### Requisitos de Licenciamento

Ferramentas, bibliotecas, frameworks, fontes, imagens e demais componentes utilizados devem permitir uso e distribuição no contexto acadêmico. Componentes de terceiros e suas licenças devem ser identificados na documentação técnica.

O projeto não deve incorporar recursos cuja licença impeça a inclusão do protótipo no pacote final da disciplina.

### Aspectos Legais, Direitos Autorais e Outros Avisos

O sistema deve tratar dados de conta e de projetos de maneira responsável, restringindo sua utilização às finalidades do protótipo. Materiais de terceiros devem respeitar os respectivos direitos autorais, marcas e condições de uso.

Não é reivindicada certificação formal de conformidade legal para o protótipo acadêmico. Caso o sistema seja colocado em produção, deverão ser identificadas e atendidas as obrigações legais aplicáveis ao ambiente e aos dados tratados.

### Padrões Aplicáveis

- A aplicação deve observar padrões e boas práticas compatíveis com navegadores web modernos.
- A interface deve manter terminologia, navegação e apresentação consistentes.
- O desenvolvimento deve adotar práticas de proteção de dados, controle de acesso e prevenção de exposição de informações sensíveis.
- Os artefatos do projeto devem permanecer consistentes com o enunciado, as histórias de usuário e as decisões de arquitetura.

## Documentação do Sistema

- **RD-01:** o projeto deve manter as histórias de usuário e esta especificação de requisitos atualizadas.
- **RD-02:** o projeto deve conter documentação de visão, arquitetura, interface, banco de dados e infraestrutura.
- **RD-03:** o protótipo deve possuir instruções para configuração, instalação e execução.
- **RD-04:** decisões técnicas, dependências e licenças de componentes de terceiros devem ser registradas.
- **RD-05:** os cenários de teste do sistema devem demonstrar um caso de sucesso para cada serviço provido.
- **RD-06:** a entrega final deve conter os documentos textuais em PDF, o protótipo e o vídeo demonstrativo.
