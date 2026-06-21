# Caderno de Arquitetura

## Finalidade

Este documento descreve a filosofia, os objetivos, as decisões, as restrições, as justificativas e os elementos arquiteturais que orientarão o projeto e a implementação do Sistema Kanban no Protótipo 1.0. A arquitetura transforma as necessidades apresentadas no [[02-Visao-e-Escopo/Documento-de-Visao-e-Escopo|Documento de Visão e Escopo]], os requisitos da [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Especificação de Requisitos do Sistema como um Todo]] e as [[04-Historias-de-Usuario/Historias-de-Usuario|Histórias de Usuário]] em uma organização técnica coerente.

O documento também estabelece limites para a implementação, explicita as dependências adotadas e apresenta as perspectivas necessárias para compreender a estrutura lógica, a execução e a realização dos casos de uso arquiteturalmente significativos.

## Objetivos e Filosofia da Arquitetura

A filosofia adotada é a de um monólito modular em camadas, executado como aplicação web e dimensionado para uma demonstração acadêmica local. Essa abordagem reduz a complexidade operacional do Protótipo 1.0 sem eliminar a separação entre apresentação, regras de negócio e persistência exigida pelos requisitos.

Os objetivos arquiteturais são:

- oferecer cadastro e autenticação de usuários com armazenamento seguro de senhas e controle de sessão;
- restringir projetos, quadros, raias, cartões e métricas aos usuários participantes do respectivo projeto;
- preservar a integridade dos dados em operações de criação, atualização, exclusão e movimentação;
- manter apresentação, negócio e persistência com responsabilidades e dependências claramente separadas;
- sustentar as regras das colunas `A Fazer`, `Fazendo` e `Feito`, das raias, dos cartões e do limite WIP;
- registrar a posição inicial e as movimentações dos cartões para calcular métricas a partir de dados persistidos;
- permitir instalação, execução e manutenção compatíveis com o prazo e o ambiente acadêmico;
- atender às metas de desempenho de 2 segundos para pelo menos 95% das operações comuns, 3 segundos para carregar até 300 cartões, 3 segundos para calcular métricas sobre até 1.000 movimentações e funcionamento correto com pelo menos cinco sessões autenticadas simultâneas;
- manter compatibilidade com versões estáveis atuais de navegadores baseados em Chromium e do Mozilla Firefox.

A simplicidade de implantação tem prioridade sobre distribuição e escalabilidade horizontal. O Protótipo 1.0 não exige microsserviços, processamento assíncrono, integração com serviços externos nem uma aplicação cliente separada do servidor web.

## Suposições e Dependências

### Suposições

As seguintes suposições completam aspectos não determinados pelo enunciado e orientam a arquitetura:

- **Suposição de ambiente:** a demonstração ocorrerá em um único computador com Python e um navegador compatível instalados.
- **Suposição de conectividade:** navegador e aplicação poderão executar no mesmo computador ou em uma rede local confiável durante a demonstração.
- **Suposição de carga:** o volume principal estará limitado a 300 cartões por quadro, 1.000 movimentações por consulta de métricas e cinco sessões autenticadas simultâneas, conforme as metas de qualidade definidas.
- **Suposição de operação:** o Protótipo 1.0 será executado como uma única instância da aplicação, com um único arquivo de banco de dados SQLite.
- **Suposição de integração:** não haverá dependência de APIs, dispositivos ou serviços externos para realizar as funcionalidades obrigatórias.
- **Suposição de implantação:** HTTP será suficiente no ambiente local; uma implantação exposta em rede pública deverá acrescentar HTTPS na infraestrutura, sem alterar as regras de negócio.

### Dependências

As versões efetivamente utilizadas deverão ser registradas na [[08-Prototipo/Referencia-do-Codigo|Referência do Código]] e fixadas no arquivo de dependências do protótipo.

| Dependência | Finalidade | Impacto na arquitetura | Licença de referência |
| --- | --- | --- | --- |
| Python | Runtime da aplicação | Define a linguagem dos módulos de apresentação, negócio e persistência. | Python Software Foundation License |
| Flask | Framework web | Controla o ciclo requisição-resposta, as rotas, a configuração e a integração dos módulos em uma única aplicação. | BSD-3-Clause |
| Jinja | Templates HTML | Mantém a apresentação renderizada no servidor e evita a necessidade de uma aplicação SPA ou de uma API pública no Protótipo 1.0. | BSD-3-Clause |
| Flask-SQLAlchemy e SQLAlchemy | Mapeamento e acesso a dados | Implementam a interface interna de persistência e as transações sem expor o banco às rotas ou aos templates. | BSD-3-Clause e MIT, respectivamente |
| Flask-Login | Controle de sessão | Gerencia a identificação do usuário autenticado e a proteção inicial das rotas. A autorização por projeto permanece sob responsabilidade da camada de negócio. | MIT |
| Werkzeug | Segurança e utilidades HTTP | Fornece geração e verificação de hash de senha e funções utilizadas pelo Flask. | BSD-3-Clause |
| SQLite | SGBD relacional embutido | Persiste os dados em arquivo local, sem exigir um serviço de banco separado, e condiciona a implantação a uma única instância da aplicação. | Domínio público |
| Architecture Notebook | Template documental do professor | Determina a ordem e a hierarquia deste documento; não impõe estrutura ao código executável. | Material fornecido para a disciplina |

As licenças listadas permitem o uso acadêmico planejado. Antes da entrega, as versões e licenças dos componentes instalados deverão ser conferidas em seus metadados oficiais, conforme o requisito de documentação de terceiros.

## Requisitos Arquiteturalmente Significativos

As fontes completas são a [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Especificação de Requisitos do Sistema como um Todo]], as [[04-Historias-de-Usuario/Historias-de-Usuario|Histórias de Usuário]], o [[06-Interface/Projeto-de-Interface|Projeto de Interface]] e o [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Físico de Banco de Dados]]. A tabela identifica os requisitos que exercem maior influência sobre a estrutura e o comportamento da solução.

| Grupo | Requisitos relevantes | Impacto arquitetural |
| --- | --- | --- |
| Cadastro e autenticação | HU01, HU02 e RNF-SEG-01 a RNF-SEG-05 | Exigem conta única por e-mail, hash de senha, sessão autenticada, mensagens que não revelem dados sensíveis e encerramento efetivo da sessão. |
| Acesso por projeto | RN-ACE-01, RN-ACE-02 e RNF-SEG-02 | Exigem verificação de participação antes de toda operação sobre projeto, quadro, raia, cartão ou métrica. |
| Gerenciamento Kanban | HU03 a HU05, RN-KAN-01 e RN-KAN-02 | Exigem serviços para quadros, raias e cartões, preservando colunas obrigatórias e os campos obrigatórios do cartão. |
| Movimentações | HU06, HU07, RN-KAN-03, RNF-CON-02 e RNF-CON-03 | Exigem transação única para validar o destino, atualizar a posição e registrar o histórico sem atualizações parciais. |
| Limite WIP | HU08, RN-KAN-04 e RI-IU-07 | Exigem persistência por coluna e cálculo da quantidade atual para produzir aviso sem bloquear a movimentação. |
| Métricas de fluxo | HU09 a HU12, RN-MET-01 a RN-MET-04 e RNF-CON-05 | Exigem histórico válido, instantes em UTC e consultas para cycle time, lead time, throughput e work-in-progress. |
| Persistência | RNF-CON-01, RI-SW-01, RI-SW-02 e RS-04 | Exigem banco persistente, integridade relacional e uma interface interna que impeça o acoplamento da apresentação ao armazenamento. |
| Desempenho | RNF-DES-01 a RNF-DES-04 | Orientam índices, consultas, paginação ou limitação de resultados quando necessária e configuração de concorrência do SQLite. |
| Suportabilidade | RNF-SUP-01 a RNF-SUP-05 e RD-03 a RD-05 | Exigem módulos separados, configuração externa ao código, documentação de execução e cenários de teste rastreáveis. |
| Interface e comunicação | RI-IU-01 a RI-IU-10 e RI-COM-01 a RI-COM-03 | Exigem páginas web consistentes, formulários validados, mensagens padronizadas e comunicação HTTP local ou HTTPS em produção. |

## Decisões, Restrições e Justificativas

As decisões desta seção são diretrizes para a futura implementação. Elas não indicam que o protótipo já foi construído.

| Decisão ou restrição | Justificativa | Consequência para a implementação |
| --- | --- | --- |
| Adotar um monólito modular em Flask. | O escopo e a carga do Protótipo 1.0 não justificam componentes distribuídos. | Os módulos serão implantados em um único processo e versionados como uma única aplicação. |
| Renderizar HTML no servidor com Jinja. | A solução precisa de uma interface web, mas não exige uma SPA nem clientes externos. | O navegador enviará requisições HTTP e formulários; não será criada uma API REST pública no Protótipo 1.0. |
| Separar apresentação, serviços de negócio e persistência. | RNF-SUP-01, RNF-SUP-02, RI-SW-02 e RS-04 exigem responsabilidades compreensíveis e baixo acoplamento. | Rotas e templates não conterão consultas SQL nem regras de autorização, movimentação, WIP ou métricas. |
| Direcionar dependências da apresentação para serviços e dos serviços para repositórios. | Uma direção única reduz acoplamento e facilita testes. | A camada de persistência não dependerá da interface web, e os templates receberão somente dados preparados pela aplicação. |
| Usar SQLite como SGBD do Protótipo 1.0. | O banco embutido dispensa serviço separado e facilita a demonstração local. | A aplicação utilizará uma única instância e um arquivo de banco protegido contra inclusão indevida no pacote de código quando contiver dados reais. |
| Habilitar chaves estrangeiras, modo WAL e tempo de espera para bloqueios em cada conexão SQLite. | A configuração preserva integridade e melhora a convivência entre leituras e escritas curtas nas cinco sessões previstas. | Escritas continuarão serializadas; transações deverão ser breves e falhas por bloqueio deverão produzir erro controlado e rollback. |
| Executar cada operação de escrita como uma transação atômica. | Operações rejeitadas não podem produzir estado parcial. | Atualização da posição e criação do histórico ocorrerão na mesma transação; qualquer falha desfará o conjunto da operação. |
| Autenticar por sessão e armazenar somente hash de senha produzido pelo Werkzeug. | Atende aos requisitos de segurança sem depender de um provedor externo. | Senhas em texto simples não serão persistidas, registradas em log, incluídas em URL nem devolvidas em mensagens. |
| Autorizar o recurso pela participação no projeto em todos os serviços protegidos. | Estar autenticado não é suficiente para acessar qualquer projeto. | Identificadores recebidos do navegador sempre serão resolvidos no contexto do usuário autenticado; acesso indevido retornará resposta controlada. |
| Criar as colunas `A Fazer`, `Fazendo` e `Feito` junto com cada quadro. | As três colunas são obrigatórias e sustentam as regras de movimentação e métricas. | A implementação não permitirá renomear ou excluir essas etapas no Protótipo 1.0. |
| Registrar a posição inicial e cada movimentação em `historico_cartoes`. | O estado atual isolado não permite reconstruir as primeiras entradas nas colunas. | O histórico será a fonte das métricas temporais e não poderá ser alterado por operações comuns da interface. |
| Calcular métricas sob demanda. | Evita duplicação e divergência entre valores derivados e eventos persistidos. | Não existirão tabelas de resultados; consultas usarão índices e as definições consolidadas das quatro métricas. |
| Tratar o limite WIP como aviso. | O enunciado exige estabelecer e acompanhar o limite, mas o Protótipo 1.0 não exige bloqueio. | Uma movimentação poderá ser concluída ao atingir ou ultrapassar o limite, acompanhada de mensagem e contagem atualizada. |
| Persistir instantes em UTC e datas no formato ISO 8601. | Uma representação uniforme evita ambiguidades nos cálculos e na persistência textual do SQLite. | A camada de apresentação converterá e formatará valores quando necessário, sem alterar o instante armazenado. |
| Manter endereços, portas, modo de execução e segredo de sessão configuráveis. | RNF-SUP-04 e RI-COM-02 impedem que parâmetros de ambiente fiquem fixos no código. | Valores sensíveis não terão padrão adequado a produção e não serão versionados. |
| Não integrar serviços externos no Protótipo 1.0. | Nenhuma integração é obrigatória e cada dependência adicional aumentaria o risco de implantação. | Cadastro, autenticação, persistência e métricas funcionarão integralmente no ambiente local. |
| Preservar as regras de exclusão do projeto físico. | A exclusão deve manter integridade e previsibilidade. | Quadros e cartões removerão dependências conforme definido; raias e colunas ocupadas não serão excluídas diretamente. |

## Mecanismos Arquiteturais

Todos os mecanismos estão no estado **planejado** até a implementação e a validação do protótipo.

### Autenticação e Sessão

**Finalidade:** identificar o usuário e proteger as funcionalidades internas. **Atributos:** e-mail único, hash de senha, cookie de sessão e encerramento explícito. **Funcionamento:** Flask-Login manterá a identidade na sessão; Werkzeug produzirá e verificará o hash. Falhas de autenticação usarão mensagem genérica, e o logout invalidará o acesso às rotas protegidas.

### Autorização por Projeto

**Finalidade:** impedir acesso a projetos dos quais o usuário não participa. **Atributos:** verificação centralizada, negação por padrão e aplicação a leituras e escritas. **Funcionamento:** antes de executar o caso de uso, o serviço consultará `usuarios_projetos` usando o usuário da sessão e o projeto associado ao recurso solicitado. A apresentação não será considerada uma barreira de segurança.

### Validação de Entrada

**Finalidade:** impedir que dados ausentes ou inválidos alcancem as regras de negócio e a persistência. **Atributos:** validação no servidor, mensagens compreensíveis e nenhuma exposição de detalhes internos. **Funcionamento:** formulários serão convertidos em dados tipados e validados; regras que envolvem mais de uma entidade, como responsável participante e destino no mesmo quadro, serão verificadas pelos serviços.

### Persistência e Transações

**Finalidade:** manter dados válidos após recarregamento e reinicialização. **Atributos:** repositórios, SQLAlchemy, chaves estrangeiras, restrições, índices e atomicidade. **Funcionamento:** serviços delimitarão a transação e usarão repositórios para consultar ou modificar o SQLite. Erros de integridade, bloqueio ou execução provocarão rollback e uma resposta controlada.

### Gerenciamento e Movimentação de Cartões

**Finalidade:** preservar as informações e a posição dos cartões durante operações Kanban. **Atributos:** quadro, raia e coluna de destino consistentes; histórico imutável pela interface; executor autenticado. **Funcionamento:** o serviço validará autorização e destino, atualizará `cartoes`, inserirá o evento em `historico_cartoes` e confirmará ambas as alterações em uma única transação.

### Controle de Limite WIP

**Finalidade:** configurar e acompanhar o máximo de cartões por coluna. **Atributos:** valor inteiro maior ou igual a zero, `NULL` para limite não configurado e aviso não bloqueante. **Funcionamento:** após carregar ou movimentar cartões, o serviço comparará a contagem da coluna com `limite_wip`; quando a quantidade atingir ou ultrapassar o valor, a apresentação exibirá quantidade e limite.

### Cálculo de Métricas

**Finalidade:** fornecer cycle time, lead time, throughput e work-in-progress sem persistir resultados derivados. **Atributos:** consultas reproduzíveis, eventos válidos e período explícito para throughput. **Funcionamento:** cycle time usará a primeira entrada em `Fazendo` e a primeira entrada em `Feito`; lead time usará a criação e a primeira entrada em `Feito`; throughput contará cartões distintos que entraram em `Feito` no período; work-in-progress contará a posição atual em `Fazendo`. Cartões sem os eventos necessários não terão duração calculada.

### Interface e Mensagens

**Finalidade:** apresentar os casos de uso e seus resultados de forma consistente. **Atributos:** HTML renderizado no servidor, terminologia uniforme, rótulos textuais e padrões de sucesso, erro e aviso. **Funcionamento:** rotas transformarão respostas dos serviços em modelos de apresentação para os templates Jinja. Informações obrigatórias não dependerão somente de cor, e mensagens não conterão senha, segredo de sessão, SQL ou rastros internos.

## Abstrações Principais

| Abstração | Responsabilidade arquitetural |
| --- | --- |
| Usuário | Representa a conta autenticável, identificada por nome e e-mail e protegida por hash de senha. |
| Projeto | Delimita o espaço de colaboração, autorização, quadros e métricas acessíveis. |
| Participação | Associa usuário e projeto e constitui a fonte da autorização por projeto. |
| Quadro | Agrega a estrutura Kanban de um projeto e cria as três colunas obrigatórias. |
| Raia | Organiza grupos ou fluxos dentro de um quadro e determina parte da posição do cartão. |
| Coluna | Representa `A Fazer`, `Fazendo` ou `Feito`, mantém a ordem e o limite WIP opcional. |
| Cartão | Representa uma atividade com os campos obrigatórios e sua posição atual em uma raia e uma coluna. |
| Evento do histórico | Registra criação ou movimentação, posições de origem e destino, executor e instante em UTC. |
| Sessão autenticada | Mantém a identidade do usuário entre requisições sem substituir a autorização por projeto. |
| Serviço de métricas | Interpreta cartões, colunas e eventos persistidos segundo as quatro definições consolidadas. |

As oito primeiras abstrações persistentes correspondem às tabelas `usuarios`, `projetos`, `usuarios_projetos`, `quadros`, `raias`, `colunas`, `cartoes` e `historico_cartoes` detalhadas no [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Físico de Banco de Dados]]. Sessão e serviço de métricas são abstrações de execução e não exigem tabelas próprias.

## Camadas ou Framework Arquitetural

O sistema adotará o padrão de camadas com dependências dirigidas ao armazenamento:

| Camada | Componentes previstos | Responsabilidades | Não deve realizar |
| --- | --- | --- | --- |
| Cliente | Navegador, HTML, CSS e formulários | Exibir páginas, coletar dados e enviar requisições HTTP. | Autorizar acesso, calcular métricas ou acessar o banco. |
| Apresentação | Rotas Flask, controladores e templates Jinja | Interpretar requisições, acionar serviços, selecionar respostas e renderizar mensagens e páginas. | Executar SQL ou concentrar regras de negócio. |
| Aplicação e negócio | Serviços de autenticação, acesso, quadros, raias, cartões, movimentações, WIP e métricas | Coordenar casos de uso, validar regras, autorizar recursos e delimitar transações. | Depender de HTML ou assumir que a interface já validou a autorização. |
| Persistência | Repositórios, modelos e sessão SQLAlchemy | Consultar e modificar entidades, aplicar transações e traduzir falhas de armazenamento. | Decidir regras de interface ou permitir acesso direto pelos templates. |
| Armazenamento | SQLite | Manter tabelas, chaves, restrições, índices e dados persistentes. | Implementar mensagens de usuário ou decisões de navegação. |

O fluxo normal será `navegador → apresentação → serviço de negócio → repositório → SQLite`. A resposta percorrerá o caminho inverso com dados preparados para o template. Flask organiza a entrada HTTP e a composição dos módulos; Jinja limita-se à apresentação; SQLAlchemy materializa a interface de persistência; SQLite mantém o estado durável.

## Perspectivas Arquiteturais

### Perspectiva Lógica

| Módulo | Responsabilidade | Colaborações principais |
| --- | --- | --- |
| Autenticação | Cadastro, login, logout, hash e identidade da sessão. | Usuários, Flask-Login e Werkzeug. |
| Acesso | Seleção de projetos e autorização por participação. | Autenticação, participações e todos os serviços protegidos. |
| Quadros e raias | CRUD de quadros e raias e criação das colunas obrigatórias. | Acesso, persistência e apresentação do quadro. |
| Cartões | CRUD dos cartões e validação dos campos obrigatórios. | Acesso, participantes, quadros, raias e colunas. |
| Movimentações | Alteração de coluna ou raia com registro atômico do histórico. | Cartões, histórico, WIP e transações. |
| WIP | Configuração do limite e comparação com a quantidade atual. | Colunas, cartões, movimentações e interface. |
| Métricas | Cálculo sob demanda das quatro métricas consolidadas. | Cartões, colunas, histórico e filtros de período. |
| Persistência | Modelos, repositórios, transações e configuração SQLite. | Todos os serviços de aplicação. |

A visão lógica dos dados é a definida no projeto físico: projetos agregam quadros; quadros agregam raias, colunas e cartões; usuários participam de projetos e podem ser responsáveis por cartões; cada cartão possui uma sequência de eventos de histórico. Chaves estrangeiras simples e compostas impedem que posições e eventos atravessem os limites de seus quadros.

### Perspectiva Operacional

No ambiente acadêmico, o sistema funcionará com três elementos: um navegador, um processo da aplicação Flask e um arquivo SQLite. O navegador fará requisições HTTP ao endereço e à porta configurados. O processo Flask atenderá as sessões, executará os serviços e abrirá conexões controladas com o arquivo do banco.

A aplicação executará em uma única instância, pois o arquivo SQLite não será compartilhado entre múltiplos servidores. O modo WAL permitirá que leituras prossigam durante uma escrita, enquanto o tempo de espera reduzirá falhas transitórias por bloqueio. As escritas permanecerão curtas e transacionais. Uma falha da aplicação não deverá deixar operações parcialmente confirmadas; após reinicialização controlada, os dados confirmados continuarão disponíveis.

HTTP atende à demonstração local. Caso a solução seja implantada em rede pública, a infraestrutura deverá incluir um servidor WSGI apropriado e terminação HTTPS, mantendo o processo Flask e o arquivo SQLite fora do acesso direto do navegador. Essa configuração de produção é uma possibilidade arquitetural, não uma exigência do Protótipo 1.0.

### Perspectiva de Casos de Uso

| Casos de uso | Realização arquitetural |
| --- | --- |
| HU01 - Criar Conta e HU02 - Autenticar Usuário | Apresentação → autenticação → repositório de usuários → SQLite; login cria a sessão e logout a encerra. |
| HU03 - Gerenciar Quadros | Apresentação → acesso por projeto → serviço de quadros → repositórios; a criação inclui as três colunas obrigatórias na mesma transação. |
| HU04 - Gerenciar Raias | Apresentação → acesso por projeto → serviço de raias → repositórios; exclusão verifica a existência de cartões. |
| HU05 - Gerenciar Cartões | Apresentação → acesso por projeto → serviço de cartões → repositórios; responsável, raia e coluna são validados no contexto do quadro. |
| HU06 - Mover entre Colunas e HU07 - Mover entre Raias | Apresentação → acesso → serviço de movimentação → cartão e histórico em transação única → verificação WIP. |
| HU08 - Definir Limite WIP | Apresentação → acesso → serviço WIP → repositório de colunas; consulta compara limite e contagem atual. |
| HU09 - Consultar Cycle Time e HU10 - Consultar Lead Time | Apresentação → acesso → serviço de métricas → consultas à criação e às primeiras entradas registradas no histórico. |
| HU11 - Consultar Throughput | Apresentação → acesso → serviço de métricas → contagem de cartões distintos com primeira entrada em `Feito` no período. |
| HU12 - Consultar Work-in-Progress | Apresentação → acesso → serviço de métricas → contagem da posição atual dos cartões em `Fazendo`. |

Essa perspectiva mantém a rastreabilidade entre todas as histórias obrigatórias e os módulos, mecanismos e dados responsáveis por realizá-las.
