---
title: Plano de Implementacao do Prototipo
date: 2026-06-20
status: planejado
tags:
  - prototipo
  - implementacao
  - planejamento
---

# Plano de Implementacao do Sistema Kanban

## 1. Finalidade

Este plano orienta a construcao incremental do Sistema Kanban em `08-Prototipo/sistema-kanban`. O codigo sera desenvolvido e executado com Python no WSL, usando uma `.venv` persistente dentro da pasta do prototipo. A interface sera acessada pelo navegador do Windows em `http://localhost:5000`.

O plano e o controle central entre conversas. Cada conversa deve tratar uma unica etapa, indicada explicitamente pelo usuario, e terminar no proximo teste manual. Nao serao criados testes automatizados; a validacao funcional sera realizada manualmente pelo usuario.

> [!important] Fonte de verdade
> A implementacao deve seguir os documentos indicados em cada etapa. Este plano organiza o trabalho, mas nao substitui requisitos, historias, arquitetura, interface ou projeto fisico de banco de dados.

## 2. Protocolo Entre Conversas

### 2.1 Prompt Padrao

Em uma nova conversa, usar:

```text
Leia 08-Prototipo/Plano-de-Implementacao.md e trabalhe somente na Etapa N.
```

### 2.2 Regras de Execucao

1. O agente deve ler integralmente este plano.
2. O agente deve ler apenas os documentos apontados pela etapa solicitada, alem de `AGENTS.md`.
3. Antes de editar, deve inspecionar o codigo existente e o registro da etapa anterior.
4. O agente nao deve iniciar outra etapa na mesma conversa.
5. Ao terminar a implementacao, deve marcar a etapa como `Aguardando teste manual` e informar os comandos e o roteiro de teste.
6. O usuario executa o teste e relata aprovacao ou falhas.
7. Falhas mantêm a etapa como `Em correcao`; o agente deve corrigi-las sem avancar o escopo.
8. Depois da aprovacao do usuario, o agente marca a etapa como `Concluida` e cria um commit Git exclusivo.
9. O agente registra arquivos alterados, decisoes, comandos, resultado e pendencias no registro da etapa.

### 2.3 Estados Permitidos

- `Pendente`
- `Em implementacao`
- `Aguardando teste manual`
- `Em correcao`
- `Concluida`

## 3. Acompanhamento

| Etapa | Descricao | Estado | Commit |
| --- | --- | --- | --- |
| 0 | Ambiente e repositorio | Concluida | `dc23d43` |
| 1 | Persistencia e comandos administrativos | Concluida | `a9c6e78` |
| 2 | Cadastro, sessao e participacao | Concluida | `e830035` |
| 3 | Gerenciamento de quadros | Concluida | `4fec052` |
| 4 | Raias e limite WIP | Concluida | `e7bd1c8` |
| 5 | Gerenciamento de cartoes | Concluida | `7ffc01e` |
| 6 | Movimentacao e historico | Concluida | `466fa38` |
| 7 | Metricas | Concluida | `da50047` |
| 8 | Fidelidade da interface | Concluida | `3bf029c` |
| 9 | Qualidade e carga manual | Concluida | `350b331` |
| 10 | Encerramento do codigo funcional | Concluida | `178e3aa` |

## 4. Regras Globais da Implementacao

- Preservar todos os artefatos ja validados.
- Seguir `AGENTS.md` e as decisoes de [[00-Referencia/Continuidade-do-Trabalho|Continuidade do Trabalho]].
- Usar o nome `Sistema Kanban` e a versao planejada `Prototipo 1.0`.
- Implementar um monolito modular em camadas: navegador, apresentacao, servicos, repositorios e SQLite.
- Direcionar o fluxo como `navegador -> apresentacao -> servico -> repositorio -> SQLite`.
- Usar Python, Flask, Jinja, Flask-SQLAlchemy, SQLAlchemy, Flask-Login, Werkzeug e SQLite.
- Renderizar HTML no servidor, sem SPA e sem API REST publica.
- Usar CSS proprio e JavaScript simples somente como melhoria progressiva.
- Manter configuracoes dependentes do ambiente fora do codigo.
- Nunca versionar `.env`, banco com dados reais, credenciais ou chaves de sessao.
- Validar entradas e autorizacao no servidor; a interface nao e uma barreira de seguranca.
- Nao mostrar senhas, SQL, rastros internos ou outros dados sensiveis em URLs e mensagens.
- Restringir projetos, quadros, raias, cartoes, movimentacoes e metricas aos participantes do projeto.
- Nao implementar CRUD de projetos.
- Nao criar papeis persistentes: todos os participantes possuem as mesmas operacoes do prototipo.
- Manter as colunas `A Fazer`, `Fazendo` e `Feito` em todo quadro.
- Calcular metricas sob demanda, sem tabelas de resultados derivados.
- Tratar o limite WIP como aviso, sem bloquear criacoes ou movimentacoes.
- Persistir instantes em UTC e datas sem horario em `AAAA-MM-DD`.
- Executar escritas como transacoes atomicas e realizar rollback em caso de falha.
- Nao acrescentar funcionalidades fora do enunciado sem registrar explicitamente uma suposicao ou decisao de projeto.

## 5. Etapas de Implementacao

### Etapa 0 - Ambiente e Repositorio

**Estado:** Concluida

**Documentos obrigatorios:**

- `AGENTS.md`
- [[00-Referencia/Continuidade-do-Trabalho|Continuidade do Trabalho]]
- [[08-Prototipo/Escopo-do-Prototipo|Escopo do Prototipo]]
- [[05-Arquitetura/Architecture-Notebook#Suposições e Dependências|Suposicoes e Dependencias]]
- [[05-Arquitetura/Architecture-Notebook#Camadas ou Framework Arquitetural|Camadas ou Framework Arquitetural]]

**Passos do agente:**

1. Verificar `python3 --version`, disponibilidade de `venv` e estado atual da pasta.
2. Criar `08-Prototipo/sistema-kanban` e inicializar um repositorio Git nessa pasta.
3. Criar `.gitignore` para `.venv`, `.env`, `instance`, bancos SQLite, caches, logs e arquivos temporarios.
4. Criar a `.venv` do WSL e instalar as dependencias mediante aprovacao de rede, se necessaria.
5. Criar a estrutura modular com application factory, configuracao, extensoes, apresentacao, servicos, repositorios, templates e arquivos estaticos.
6. Criar `requirements.txt` com versoes exatas efetivamente instaladas.
7. Criar `.env.example`, sem segredos reais, com `SECRET_KEY`, `DATABASE_URL`, `FLASK_HOST`, `FLASK_PORT` e modo de execucao.
8. Criar `run.py`, README inicial e uma pagina de diagnostico sem funcionalidades Kanban.
9. Executar verificacao de importacao e inicializacao; nao criar testes automatizados.

**Passos do usuario:**

1. Aprovar instalacoes que precisem de rede.
2. Abrir no navegador Windows o endereco apresentado pelo Flask.
3. Parar e iniciar novamente a aplicacao usando a mesma `.venv`.

**Teste manual:** a pagina de diagnostico carrega em `localhost:5000` antes e depois da reinicializacao.

**Criterio de conclusao:** estrutura executavel, configuracao externa e ambiente persistente documentados.

**Commit apos aprovacao:** `etapa 0: preparar ambiente e estrutura inicial`

### Etapa 1 - Persistencia e Comandos Administrativos

**Estado:** Concluida

**Documentos obrigatorios:**

- [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Fisico de Banco de Dados]] completo
- [[05-Arquitetura/Architecture-Notebook#Persistência e Transações|Persistencia e Transacoes]]
- [[05-Arquitetura/Architecture-Notebook#Perspectiva Operacional|Perspectiva Operacional]]

**Passos do agente:**

1. Implementar exatamente as tabelas `usuarios`, `projetos`, `usuarios_projetos`, `quadros`, `raias`, `colunas`, `cartoes` e `historico_cartoes`.
2. Reproduzir nomes, tipos, nulabilidade, checks, unicidade, FKs simples e compostas, regras diferidas e indices do projeto fisico.
3. Aplicar as regras de cascata para quadros e cartoes e de restricao para usuarios, projetos, raias e colunas referenciadas.
4. Configurar cada conexao SQLite com `foreign_keys = ON`, modo WAL e tempo de espera para bloqueios.
5. Criar `flask init-db`, sem apagar dados existentes.
6. Criar `flask seed-demo`, com entrada interativa de nome, e-mail, senha e nome do projeto, sem exibir a senha.
7. Criar `flask associar-usuario` para associar conta e projeto existentes.
8. Tornar os comandos idempotentes e produzir mensagens compreensiveis.

**Passos do usuario:** executar `init-db`, `seed-demo` e depois repetir os comandos.

**Teste manual:** confirmar que o banco e criado, dados nao sao duplicados e permanecem apos reiniciar a aplicacao.

**Criterio de conclusao:** esquema e configuracoes correspondem ao projeto fisico e os dados demonstrativos podem ser preparados sem CRUD de projetos.

**Commit apos aprovacao:** `etapa 1: implementar persistencia e dados demonstrativos`

### Etapa 2 - Cadastro, Sessao e Participacao

**Estado:** Concluida

**Documentos obrigatorios:**

- [[04-Historias-de-Usuario/Historias-de-Usuario#HU01 - Criar Conta|HU01]]
- [[04-Historias-de-Usuario/Historias-de-Usuario#HU02 - Autenticar Usuário|HU02]]
- requisitos `RNF-SEG-01` a `RNF-SEG-05` e `RN-ACE-01` a `RN-ACE-02` em [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]]
- [[06-Interface/Projeto-de-Interface#5.1 Storyboard 01 - Cadastro e Autenticação|Storyboard 01]]
- [[05-Arquitetura/Architecture-Notebook#Autenticação e Sessão|Autenticacao e Sessao]]
- [[05-Arquitetura/Architecture-Notebook#Autorização por Projeto|Autorizacao por Projeto]]

**Passos do agente:**

1. Implementar `/cadastro`, `/login`, `/logout` e `/projetos`.
2. Validar nome, formato e unicidade do e-mail, senha e confirmacao.
3. Armazenar somente hash gerado pelo Werkzeug.
4. Gerenciar sessao com Flask-Login e impedir acesso anonimo as paginas internas.
5. Centralizar autorizacao por participacao e aplica-la a leituras e escritas.
6. Mostrar mensagem generica para credenciais invalidas.
7. Permitir que usuario sem participacao veja uma lista vazia com orientacao compreensivel.

**Passos do usuario:** criar contas e usar o comando `associar-usuario` quando precisar dar acesso ao projeto demonstrativo.

**Teste manual:** executar CT01, incluindo cadastro incompleto, e-mail duplicado, login correto e incorreto, logout e tentativa de rota protegida.

**Criterio de conclusao:** autenticacao, encerramento de sessao e acesso por participacao funcionam sem expor dados sensiveis.

**Commit apos aprovacao:** `etapa 2: implementar cadastro e autenticacao`

### Etapa 3 - Gerenciamento de Quadros

**Estado:** Concluida

**Documentos obrigatorios:**

- [[04-Historias-de-Usuario/Historias-de-Usuario#HU03 - Gerenciar Quadros|HU03]]
- `RN-KAN-01` em [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]]
- [[06-Interface/Projeto-de-Interface#5.2 Storyboard 02 - Seleção de Projeto e Gerenciamento de Quadros|Storyboard 02]]
- catalogo de `quadros` e `colunas` em [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Fisico de Banco de Dados]]
- [[05-Arquitetura/Architecture-Notebook#Perspectiva de Casos de Uso|Perspectiva de Casos de Uso]]

**Passos do agente:**

1. Implementar lista, criacao, consulta, edicao e exclusao de quadros no projeto selecionado.
2. Criar as colunas `A Fazer`, `Fazendo` e `Feito` na mesma transacao do quadro.
3. Impedir renomeacao ou exclusao das colunas obrigatorias.
4. Verificar participacao antes de toda operacao, inclusive por URL direta.
5. Exigir confirmacao identificando o quadro antes da exclusao.
6. Aplicar a exclusao em cascata definida no banco.

**Teste manual:** executar CT02, recarregar as paginas, reiniciar a aplicacao e tentar acessar um quadro com usuario nao participante.

**Criterio de conclusao:** CRUD persiste corretamente e todo quadro contem exatamente as tres colunas obrigatorias.

**Commit apos aprovacao:** `etapa 3: implementar gerenciamento de quadros`

### Etapa 4 - Raias e Limite WIP

**Estado:** Concluida

**Documentos obrigatorios:**

- [[04-Historias-de-Usuario/Historias-de-Usuario#HU04 - Gerenciar Raias|HU04]]
- [[04-Historias-de-Usuario/Historias-de-Usuario#HU08 - Definir Limite WIP|HU08]]
- `RN-KAN-04`, `RI-IU-03` e `RI-IU-07` em [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]]
- [[06-Interface/Projeto-de-Interface#5.3 Storyboard 03 - Gerenciamento de Raias e Limite WIP|Storyboard 03]]
- catalogo de `raias` e `colunas` em [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Fisico de Banco de Dados]]

**Passos do agente:**

1. Implementar lista, criacao, edicao e exclusao de raias.
2. Manter ordem unica e nao negativa dentro do quadro.
3. Rejeitar exclusao de raia referenciada por cartao ou historico.
4. Permitir limite WIP nulo ou inteiro maior ou igual a zero por coluna.
5. Exibir `quantidade/limite` em um chip no canto do cabecalho quando houver limite; quando nulo, exibir somente o nome da coluna.
6. Exibir aviso sempre que a quantidade atingir ou ultrapassar o limite, inclusive ao carregar a pagina.
7. Nao bloquear criacao ou movimentacao em razao do limite.

**Teste manual:** executar CT03 e testar limite vazio, zero, positivo, negativo e nao numerico.

**Criterio de conclusao:** raias e limites persistem, exclusoes respeitam integridade e avisos seguem a regra consolidada.

**Commit apos aprovacao:** `etapa 4: implementar raias e limite wip`

### Etapa 5 - Gerenciamento de Cartoes

**Estado:** Concluida

**Documentos obrigatorios:**

- [[04-Historias-de-Usuario/Historias-de-Usuario#HU05 - Gerenciar Cartões de Atividade|HU05]]
- `RN-KAN-02` e `RI-IU-05` em [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]]
- [[06-Interface/Projeto-de-Interface#5.4 Storyboard 04 - Gerenciamento de Cartões|Storyboard 04]]
- catalogo de `cartoes` e `historico_cartoes` em [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Fisico de Banco de Dados]]

**Passos do agente:**

1. Implementar criacao, consulta, edicao e exclusao de cartoes.
2. Exigir identificador, nome, responsavel, data limite, prioridade e descricao.
3. Aceitar somente prioridades `baixa`, `media` e `alta`.
4. Validar data ISO, identificador unico por quadro e campos textuais nao vazios.
5. Validar que responsavel participa do projeto e que raia e coluna pertencem ao mesmo quadro.
6. Registrar evento `criacao` com origem nula e posicao inicial completa, na mesma transacao.
7. Exigir confirmacao identificando o cartao antes da exclusao.
8. Excluir o historico em cascata junto com o cartao.

**Teste manual:** executar CT04 com dados validos e testar campos ausentes, data invalida, prioridade invalida, identificador duplicado e responsavel nao participante.

**Criterio de conclusao:** CRUD preserva todos os dados obrigatorios e cada cartao possui historico inicial valido.

**Commit apos aprovacao:** `etapa 5: implementar gerenciamento de cartoes`

### Etapa 6 - Movimentacao e Historico

**Estado:** Concluida

**Documentos obrigatorios:**

- [[04-Historias-de-Usuario/Historias-de-Usuario#HU06 - Mover Cartões entre Colunas|HU06]]
- [[04-Historias-de-Usuario/Historias-de-Usuario#HU07 - Mover Cartões entre Raias|HU07]]
- `RN-KAN-03`, `RNF-CON-02` e `RNF-CON-03` em [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]]
- [[06-Interface/Projeto-de-Interface#5.5 Storyboard 05 - Movimentação de Cartões|Storyboard 05]]
- regras de integridade e transacao em [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Fisico de Banco de Dados]]

**Passos do agente:**

1. Implementar a acao acessivel `Mover para`, com selecao explicita de coluna e raia.
2. Adicionar drag-and-drop como melhoria progressiva, reutilizando o mesmo processamento do formulario.
3. Validar autorizacao, existencia do cartao e destino no mesmo quadro.
4. Rejeitar solicitacao que nao altere coluna nem raia.
5. Atualizar a posicao e inserir evento `movimentacao` completo na mesma transacao.
6. Registrar o usuario autenticado e instante UTC.
7. Preservar todos os demais dados do cartao.
8. Recalcular WIP e apresentar aviso sem desfazer o movimento.

**Teste manual:** executar CT05, mover entre todas as colunas e raias, ultrapassar um limite WIP e reiniciar a aplicacao.

**Criterio de conclusao:** posicao e historico permanecem consistentes e nenhuma falha produz atualizacao parcial.

**Commit apos aprovacao:** `etapa 6: implementar movimentacao e historico`

### Etapa 7 - Metricas

**Estado:** Concluida

**Documentos obrigatorios:**

- HU09 a HU12 em [[04-Historias-de-Usuario/Historias-de-Usuario|Historias de Usuario]]
- `RN-MET-01` a `RN-MET-04` em [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]]
- [[06-Interface/Projeto-de-Interface#5.6 Storyboard 06 - Consulta de Métricas|Storyboard 06]]
- [[06-Interface/Projeto-de-Interface#6. Definições Apresentadas na Interface|Definicoes Apresentadas na Interface]]
- [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados#8. Suporte as Metricas|Suporte as Metricas]]

**Passos do agente:**

1. Implementar `/quadros/<id>/metricas` com data inicial e final.
2. Tratar o periodo como inclusivo nas datas informadas e validar periodo invertido ou invalido.
3. Calcular cycle time entre primeira entrada em `Fazendo` e primeira entrada em `Feito`.
4. Calcular lead time entre criacao e primeira entrada em `Feito`.
5. Calcular throughput por cartoes distintos cuja primeira entrada em `Feito` ocorreu no periodo.
6. Calcular WIP pela quantidade atual em `Fazendo`.
7. Considerar o evento inicial como entrada quando o cartao for criado diretamente em uma coluna.
8. Exibir `Sem dados suficientes` quando faltarem eventos para uma metrica temporal.
9. Apresentar as quatro definicoes como texto de ajuda.

**Teste manual:** executar CT06 usando cartoes e movimentos com instantes conhecidos e conferir cada valor manualmente.

**Criterio de conclusao:** todas as metricas reproduzem exatamente as definicoes consolidadas e usam somente dados persistidos.

**Commit apos aprovacao:** `etapa 7: implementar metricas de fluxo`

### Etapa 8 - Fidelidade da Interface

**Estado:** Concluida

**Documentos obrigatorios:**

- [[06-Interface/Projeto-de-Interface|Projeto de Interface]] completo
- [[06-Interface/Storyboards-e-Wireframes|Storyboards e Wireframes]]
- requisitos `RI-IU-01` a `RI-IU-10` em [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]]

**Passos do agente:**

1. Comparar as telas implementadas com os seis storyboards e seus wireframes.
2. Manter navegacao identificavel entre acesso, projetos, quadros, quadro Kanban, configuracoes, cartoes e metricas.
3. Uniformizar formularios e acoes de criar, consultar, editar e excluir.
4. Identificar por texto colunas, raias, prioridades, responsaveis, prazos, contagens e alertas.
5. Nao depender somente de cores para transmitir informacao.
6. Exigir confirmacao de exclusao e apresentar mensagens padronizadas de sucesso, erro e aviso.
7. Garantir que a alternativa `Mover para` funcione por teclado sem depender do drag-and-drop.
8. Manter o layout orientado a telas de computador; responsividade movel especifica permanece fora do escopo.

**Teste manual:** repetir o fluxo completo em Chromium e Firefox usando apenas instrucoes e elementos visiveis.

**Criterio de conclusao:** HU01 a HU12 possuem caminhos compreensiveis e a interface corresponde aos storyboards e requisitos de interface.

**Commit apos aprovacao:** `etapa 8: alinhar interface aos storyboards`

### Etapa 9 - Qualidade e Carga Manual

**Estado:** Concluida

**Documentos obrigatorios:**

- requisitos `RNF-USA`, `RNF-CON`, `RNF-DES` e `RNF-SUP` em [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]]
- [[00-Referencia/Continuidade-do-Trabalho#Metas de Qualidade Definidas|Metas de Qualidade Definidas]]
- [[05-Arquitetura/Architecture-Notebook#Perspectiva Operacional|Perspectiva Operacional]]

**Passos do agente:**

1. Criar comando administrativo de carga demonstrativa, fora da interface publica, para gerar ate 300 cartoes, 1.000 movimentacoes e cinco contas participantes.
2. Tornar a geracao identificavel e repetivel sem misturar dados reais de demonstracao.
3. Revisar indices e consultas usadas no quadro e nas metricas.
4. Corrigir gargalos observados pelo usuario sem alterar regras funcionais.
5. Nao criar suite de testes automatizados.

**Passos do usuario:**

1. Medir pelo navegador pelo menos 20 operacoes comuns; pelo menos 19 devem concluir em ate 2 segundos.
2. Abrir um quadro com 300 cartoes e confirmar carregamento em ate 3 segundos.
3. Consultar metricas sobre ate 1.000 movimentacoes e confirmar resposta em ate 3 segundos.
4. Usar cinco perfis ou sessoes de navegador autenticados e confirmar funcionamento correto.
5. Registrar ambiente, tempos observados e eventuais falhas.

**Criterio de conclusao:** metas de desempenho e concorrencia sao verificadas manualmente no ambiente de demonstracao.

**Commit apos aprovacao:** `etapa 9: validar qualidade e carga demonstrativa`

### Etapa 10 - Encerramento do Codigo Funcional

**Estado:** Concluida

**Documentos obrigatorios:**

- [[08-Prototipo/Cenarios-de-Teste-do-Sistema|Cenarios de Teste do Sistema]]
- [[08-Prototipo/Referencia-do-Codigo|Referencia do Codigo]]
- [[08-Prototipo/Escopo-do-Prototipo|Escopo do Prototipo]]
- secao `08. Prototipo` em [[00-Referencia/Rubrica-e-Checklist|Rubrica e Checklist]]

**Passos do agente:**

1. Corrigir apenas falhas encontradas na validacao final.
2. Revisar instalacao limpa, configuracao, inicializacao, seed e execucao descritos no README.
3. Registrar versoes efetivas, tecnologias, licencas e decisoes relevantes em [[08-Prototipo/Referencia-do-Codigo|Referencia do Codigo]].
4. Atualizar os itens concluidos em [[08-Prototipo/Escopo-do-Prototipo|Escopo do Prototipo]].
5. Refinar [[08-Prototipo/Cenarios-de-Teste-do-Sistema|Cenarios de Teste do Sistema]] somente se os passos reais exigirem detalhamento, sem alterar os servicos esperados.
6. Conferir que `.env`, banco, credenciais, caches e dados de carga nao estao versionados.
7. Nao alterar documentos validados de visao, requisitos, historias, arquitetura, interface ou banco.

**Passos do usuario:** executar CT01 a CT06 em sequencia, reiniciar a aplicacao e repetir login e consultas.

**Criterio de conclusao:** todos os servicos sao demonstraveis manualmente, os dados persistem e a rubrica do prototipo esta coberta.

**Commit apos aprovacao:** `etapa 10: concluir prototipo funcional`

## 6. Interfaces e Comportamentos Fixados

- Paginas publicas: cadastro e login.
- Paginas protegidas: projetos, quadros, quadro Kanban, configuracoes, cartoes e metricas.
- Escritas devem usar `POST`; senhas e dados sensiveis nunca integram URLs.
- O cartao exige identificador, nome, responsavel, data limite, prioridade e descricao.
- O responsavel deve participar do projeto ao qual o quadro pertence.
- Instantes usam UTC; datas sem horario usam `AAAA-MM-DD`.
- O periodo das metricas inclui integralmente as datas inicial e final informadas.
- `limite_wip = NULL` significa nao configurado; zero e um limite valido.
- Criacao e movimentacao sempre geram evento no historico.
- Exclusao de quadro e cartao aplica cascata; exclusao de raia ocupada e rejeitada.
- Colunas obrigatorias nao possuem operacoes de criacao, renomeacao ou exclusao na interface.
- Acesso negado deve produzir resposta controlada sem confirmar a existencia de dados inacessiveis.

## 7. Registro das Etapas

Ao encerrar o trabalho de uma etapa, adicionar uma entrada sem apagar registros anteriores:

```markdown
### AAAA-MM-DD - Etapa N

- Estado: Aguardando teste manual | Em correcao | Concluida
- Arquivos alterados:
- Decisoes ou suposicoes:
- Comandos para o usuario:
- Resultado do teste manual:
- Pendencias:
- Commit:
```

### 2026-06-20 - Etapa 0

- Estado: Concluida
- Arquivos alterados: `08-Prototipo/Plano-de-Implementacao.md`; em `08-Prototipo/sistema-kanban`, `.gitignore`, `.env.example`, `requirements.txt`, `run.py`, `README.md` e a estrutura `app/` de configuracao, extensoes, apresentacao, servicos, repositorios, templates e arquivos estaticos.
- Decisoes ou suposicoes: a pagina inicial e somente um diagnostico; a autenticacao possui apenas um carregador neutro exigido pelo Flask-Login; nenhuma funcionalidade Kanban ou tabela foi implementada; o SQLite futuro usara o diretorio de instancia do Flask.
- Comandos para o usuario: `cd 08-Prototipo/sistema-kanban`; `source .venv/bin/activate`; `python run.py`; abrir `http://localhost:5000`; encerrar com `Ctrl+C`; repetir a ativacao e a execucao e recarregar a pagina.
- Resultado do teste manual: aprovado pelo usuario. A pagina de diagnostico carregou no navegador antes e depois da reinicializacao com a mesma `.venv`.
- Pendencias: nenhuma na Etapa 0.
- Commit: `dc23d43` (`etapa 0: preparar ambiente e estrutura inicial`).

### 2026-06-21 - Etapa 2

- Estado: Concluida
- Arquivos alterados: consulte [[08-Prototipo/Registro-Etapa-2|Registro da Etapa 2]].
- Decisoes ou suposicoes: senha nao vazia e confirmacao identica, pois os requisitos da etapa nao definem tamanho ou composicao minima; contas novas iniciam sem participacao.
- Comandos para o usuario: iniciar a aplicacao, executar o roteiro de cadastro, login, participacao e logout registrado em [[08-Prototipo/Registro-Etapa-2|Registro da Etapa 2]].
- Resultado do teste manual: aprovado pelo usuario em 2026-06-21, sem relato de falhas.
- Pendencias: nenhuma na Etapa 2.
- Commit: `e830035` (`etapa 2: implementar cadastro e autenticacao`).

### 2026-06-21 - Etapa 3

- Estado: Concluida
- Arquivos alterados: consulte [[08-Prototipo/Registro-Etapa-3|Registro da Etapa 3]].
- Decisoes ou suposicoes: nome do quadro e obrigatorio; descricao vazia e persistida como nula; as colunas obrigatorias sao fixas no servico, com ordens de zero a dois, e nao possuem rotas de alteracao ou exclusao.
- Comandos para o usuario: iniciar a aplicacao e executar o roteiro de CRUD, persistencia, confirmacao de exclusao e acesso sem participacao registrado em [[08-Prototipo/Registro-Etapa-3|Registro da Etapa 3]].
- Resultado do teste manual: aprovado pelo usuario em 2026-06-21, sem relato de falhas.
- Pendencias: nenhuma na Etapa 3.
- Commit: `4fec052` (`etapa 3: implementar gerenciamento de quadros`).

### 2026-06-21 - Etapa 4

- Estado: Concluida
- Arquivos alterados: consulte [[08-Prototipo/Registro-Etapa-4|Registro da Etapa 4]].
- Decisoes ou suposicoes: a ordem das raias e interna, contigua e iniciada em zero; novas raias entram ao fim e a exclusao compacta as posicoes posteriores; nome de raia vazio e invalido; os tres limites WIP sao salvos em conjunto; campo vazio representa limite nao configurado e deixa o cabecalho somente com o nome da coluna; quando configurada, a proporcao aparece em um chip separado no canto do cabecalho.
- Comandos para o usuario: iniciar a aplicacao e executar o roteiro de raias, limites, persistencia, integridade e autorizacao registrado em [[08-Prototipo/Registro-Etapa-4|Registro da Etapa 4]].
- Resultado do teste manual: aprovado pelo usuario em 2026-06-21, apos os ajustes de apresentacao do limite WIP no cabecalho das colunas.
- Pendencias: nenhuma na Etapa 4.
- Commit: `e7bd1c8` (`etapa 4: implementar raias e limite wip`).

### 2026-06-21 - Etapa 5

- Estado: Concluida
- Arquivos alterados: consulte [[08-Prototipo/Registro-Etapa-5|Registro da Etapa 5]].
- Decisoes ou suposicoes: a criacao parte da combinacao de raia e coluna escolhida no quadro; a edicao altera somente os dados do cartao e preserva sua posicao, cuja mudanca pertence a Etapa 6; as prioridades sao persistidas como `baixa`, `media` e `alta`.
- Comandos para o usuario: iniciar a aplicacao e executar o roteiro de CRUD, validacoes, persistencia, integridade e autorizacao registrado em [[08-Prototipo/Registro-Etapa-5|Registro da Etapa 5]].
- Resultado do teste manual: aprovado pelo usuario em 2026-06-21, apos os ajustes visuais do chip WIP, do botao de criacao e do fundo da lista de cartoes.
- Pendencias: nenhuma na Etapa 5.
- Commit: `7ffc01e` (`etapa 5: implementar gerenciamento de cartoes`).

### 2026-06-21 - Etapa 6

- Estado: Concluida
- Arquivos alterados: consulte [[08-Prototipo/Registro-Etapa-6|Registro da Etapa 6]].
- Decisoes ou suposicoes: o formulario acessivel nos detalhes e o drag-and-drop do quadro enviam coluna e raia ao mesmo endpoint `POST`; o aviso textual WIP aparece depois do movimento e o chip do cabecalho permanece como aviso persistente ao recarregar o quadro.
- Comandos para o usuario: iniciar a aplicacao e executar o roteiro de movimentacao, historico, limite WIP, persistencia e autorizacao registrado em [[08-Prototipo/Registro-Etapa-6|Registro da Etapa 6]].
- Resultado do teste manual: aprovado pelo usuario em 2026-06-21, sem relato de falhas.
- Pendencias: nenhuma na Etapa 6.
- Commit: `466fa38` (`etapa 6: implementar movimentacao e historico`).

### 2026-06-21 - Etapa 7

- Estado: Concluida
- Arquivos alterados: consulte [[08-Prototipo/Registro-Etapa-7|Registro da Etapa 7]].
- Decisoes ou suposicoes: o periodo inicial padrao vai do primeiro dia do mes corrente ate a data corrente em UTC; a tabela de tempos apresenta os cartoes cuja primeira entrada em `Feito` ocorreu no periodo; duracoes sao exibidas em dias e `HH:MM:SS` para permitir conferencia precisa.
- Comandos para o usuario: iniciar a aplicacao e executar o roteiro de periodo, metricas temporais, throughput, WIP, eventos iniciais e autorizacao registrado em [[08-Prototipo/Registro-Etapa-7|Registro da Etapa 7]].
- Resultado do teste manual: aprovado pelo usuario em 2026-06-21, sem relato de falhas.
- Pendencias: nenhuma na Etapa 7.
- Commit: `da50047` (`etapa 7: implementar metricas de fluxo`).

### 2026-06-21 - Etapa 8

- Estado: Concluida
- Arquivos alterados: consulte [[08-Prototipo/Registro-Etapa-8|Registro da Etapa 8]].
- Decisoes ou suposicoes: a largura ampliada se aplica somente ao quadro Kanban; trilhas contextuais complementam a navegacao principal; mensagens e estados WIP receberam identificacao textual para nao dependerem somente de cor; nenhuma regra de negocio foi alterada.
- Comandos para o usuario: iniciar a aplicacao e repetir o fluxo completo dos seis storyboards em Chromium e Firefox, conforme [[08-Prototipo/Registro-Etapa-8#Roteiro de teste manual|roteiro da Etapa 8]].
- Resultado do teste manual: aprovado pelo usuario em 2026-06-21, sem relato de falhas.
- Pendencias: nenhuma na Etapa 8.
- Commit: `3bf029c` (`etapa 8: alinhar interface aos storyboards`).

### 2026-06-21 - Etapa 9

- Estado: Concluida
- Arquivos alterados: consulte [[08-Prototipo/Registro-Etapa-9|Registro da Etapa 9]].
- Decisoes ou suposicoes: a carga usa um projeto, um quadro e cinco contas reservados com identificacao `[CARGA ETAPA 9]`; repetir o comando substitui somente o quadro gerado; a senha comum das contas e informada interativamente e nao e exibida.
- Comandos para o usuario: executar `flask --app run.py carga-demo`, iniciar a aplicacao e seguir o roteiro de desempenho, persistencia e cinco sessoes em [[08-Prototipo/Registro-Etapa-9#Roteiro de teste manual|Registro da Etapa 9]].
- Resultado do teste manual: aprovado pelo usuario em 2026-06-21, sem relato de falhas.
- Pendencias: nenhuma na Etapa 9.
- Commit: `350b331` (`etapa 9: validar qualidade e carga demonstrativa`).

### 2026-06-21 - Etapa 10

- Estado: Concluida
- Arquivos alterados: consulte [[08-Prototipo/Registro-Etapa-10|Registro da Etapa 10]].
- Decisoes ou suposicoes: nenhuma regra funcional foi alterada; a revisao tornou explicita a inicializacao do banco na instalacao limpa e detalhou os cenarios finais sem mudar os servicos esperados.
- Comandos para o usuario: preparar a aplicacao conforme [[08-Prototipo/Referencia-do-Codigo|Referencia do Codigo]] e executar CT01 a CT06 em sequencia, incluindo a reinicializacao final, conforme [[08-Prototipo/Cenarios-de-Teste-do-Sistema|Cenarios de Teste do Sistema]].
- Resultado do teste manual: aprovado pelo usuario em 2026-06-21, sem relato de falhas.
- Pendencias: nenhuma na Etapa 10.
- Commit: `178e3aa` (`etapa 10: concluir prototipo funcional`).
