---
title: Descricao da Infraestrutura
status: validado
tags:
  - infraestrutura
  - implantacao-local
  - prototipo
---

# Descricao da Infraestrutura

## 1. Objetivo e Escopo

Este documento descreve o hardware, o software e os servicos necessarios para implantar e operar localmente o Sistema Kanban em seu Prototipo 1.0. A infraestrutura corresponde ao ambiente academico efetivamente usado na demonstracao: uma aplicacao web e um banco de dados executados em uma unica maquina, sem publicacao na Internet.

As decisoes sao coerentes com o [[05-Arquitetura/Architecture-Notebook|Caderno de Arquitetura]], os [[03-Requisitos-Nao-Funcionais/System-Wide-Requirements|Requisitos Nao Funcionais]], o [[07-Banco-de-Dados/Projeto-Fisico-de-Banco-de-Dados|Projeto Fisico de Banco de Dados]] e a [[08-Prototipo/Referencia-do-Codigo|Referencia do Codigo]]. Este documento nao projeta uma infraestrutura publica nem afirma que o servidor integrado do Flask seja adequado para producao.

## 2. Visao da Infraestrutura

O fluxo de execucao local e:

`navegador no Windows -> HTTP em localhost -> aplicacao Flask no WSL2 -> arquivo SQLite`

O navegador apresenta as paginas HTML renderizadas pelo Flask e envia requisicoes HTTP e formularios. O processo Python executa as camadas de apresentacao, negocio e persistencia e acessa o SQLite no sistema de arquivos local. Aplicacao e banco ficam em uma unica maquina e ha somente uma instancia da aplicacao.

Nao existem API publica, banco remoto, fila, armazenamento em nuvem ou servico externo no Prototipo 1.0. A comunicacao entre navegador e aplicacao ocorre pela interface local da maquina, e o SQLite e acessado internamente pelo SQLAlchemy, sem conexao de rede.

## 3. Hardware

O enunciado nao fixa requisitos minimos de hardware e nao foi realizado benchmark para determina-los. Portanto, os valores abaixo sao **suposicoes academicas de dimensionamento**, adotadas para a demonstracao local e nao como garantia de capacidade.

| Recurso | Minimo assumido | Finalidade e justificativa |
| --- | --- | --- |
| Processador | Arquitetura x86-64 e dois nucleos logicos | Executar simultaneamente Windows, WSL2, processo Python e navegador na carga academica prevista. |
| Memoria | 4 GB de RAM | Manter sistema hospedeiro, ambiente Linux, aplicacao, banco embutido e navegador. |
| Armazenamento | 1 GB livre | Comportar codigo, ambiente virtual, dependencias, banco SQLite, logs exibidos no terminal e copias locais de seguranca. |
| Rede | Interface local com suporte a loopback TCP/IP | Permitir a comunicacao HTTP por `127.0.0.1`; acesso a Internet nao e necessario durante a demonstracao ja preparada. |
| Entrada e saida | Tela, teclado e mouse ou touchpad | Operar terminal, formularios e quadro Kanban pelo navegador. |

Esse dimensionamento considera o limite de validacao dos requisitos: ate 300 cartoes em um quadro, 1.000 movimentacoes consultadas e cinco sessoes autenticadas. Os valores sao adequados apenas como referencia para a atividade academica; uma carga ou ambiente diferente exige medicao propria.

## 4. Software

### 4.1 Plataforma e ferramentas

| Software | Versao ou condicao utilizada | Papel na infraestrutura |
| --- | --- | --- |
| Windows com WSL2 | Ambiente hospedeiro com integracao ao WSL2 | Executa o navegador e hospeda a maquina virtual leve do Linux. |
| Ubuntu | 24.04 LTS | Sistema operacional usado para executar e administrar o prototipo. |
| Python | 3.12.3 | Runtime da aplicacao e dos comandos administrativos. |
| SQLite | Integrado ao ambiente Python | SGBD relacional embutido; persiste os dados em arquivo local. |
| Navegador | Versao estavel atual baseada em Chromium ou Mozilla Firefox | Cliente web usado no Windows para acessar a interface. |
| `venv` e `pip` | Modulos do ambiente Python | Isolam o ambiente e instalam as dependencias fixadas. |
| Terminal | Terminal do WSL | Executa preparacao, implantacao, operacao e observacao dos logs. |
| Git | Versao disponivel no ambiente | Apoia o controle de versao do codigo; nao e necessario para executar uma copia ja preparada. |

### 4.2 Aplicacao e dependencias

As dependencias diretas estao fixadas em `08-Prototipo/sistema-kanban/requirements.txt`:

| Componente | Versao | Funcao |
| --- | --- | --- |
| Flask | 3.1.3 | Ciclo HTTP, rotas, configuracao e servidor local de demonstracao. |
| Jinja | 3.1.6 | Renderizacao dos templates HTML no servidor. |
| SQLAlchemy | 2.0.51 | Mapeamento objeto-relacional e operacoes de persistencia. |
| Flask-SQLAlchemy | 3.1.1 | Integracao entre Flask e SQLAlchemy. |
| Flask-Login | 0.6.3 | Sessao e identificacao do usuario autenticado. |
| Werkzeug | 3.1.8 | Utilitarios HTTP e hash seguro de senhas. |
| python-dotenv | 1.2.2 | Carregamento da configuracao presente no arquivo `.env`. |

O servidor integrado do Flask e usado exclusivamente para a demonstracao local. Ele evita acrescentar um servidor de aplicacao e um proxy reverso a este ambiente restrito, mas nao representa uma configuracao de hospedagem publica ou de producao.

## 5. Servicos e Comunicacao

| Componente ou servico | Classificacao | Necessidade no ambiente local |
| --- | --- | --- |
| Aplicacao Flask | Servico local | Recebe requisicoes HTTP, executa os casos de uso e renderiza as paginas. |
| SQLite | Componente local embutido | Armazena contas, projetos, quadros, raias, cartoes e historico em um arquivo. Nao executa como servico de rede. |
| HTTP em `127.0.0.1:5000` | Comunicacao local | Liga o navegador do Windows ao processo Flask no WSL2. Host e porta podem ser alterados no `.env`. |
| DNS, HTTPS e hospedagem | Nao necessarios | Nao ha dominio nem exposicao publica na demonstracao local. |
| Banco gerenciado | Nao necessario | O SQLite atende ao escopo de instancia unica sem servidor separado. |
| E-mail e APIs externas | Nao necessarios | Cadastro, autenticacao e demais funcionalidades nao dependem de integracoes externas. |
| Monitoramento externo | Nao necessario | A disponibilidade e verificada manualmente no navegador e no terminal durante a demonstracao. |

### 5.1 Configuracao do ambiente

O arquivo `.env`, criado localmente a partir de `.env.example`, centraliza os parametros dependentes do ambiente:

| Variavel | Finalidade | Orientacao operacional |
| --- | --- | --- |
| `SECRET_KEY` | Assinar e proteger a sessao da aplicacao. | Substituir o exemplo por segredo local; nao publicar nem incluir em documentos. |
| `DATABASE_URL` | Indicar a URL do banco SQLite. | Manter um caminho gravavel e conhecido para permitir copia e restauracao. |
| `FLASK_HOST` | Definir o endereco de escuta. | Usar `127.0.0.1` por padrao para limitar o acesso a maquina local. |
| `FLASK_PORT` | Definir a porta HTTP. | Usar `5000` por padrao ou outra porta local livre. |
| `FLASK_DEBUG` | Ativar ou desativar o modo de depuracao. | Usar `0` na demonstracao final. |

Valores sensiveis nao devem aparecer em capturas, logs, documentos ou pacotes de entrega. O `.env` e o arquivo SQLite que contenha dados reais devem permanecer protegidos e fora do controle de versao.

## 6. Preparacao e Implantacao Local

Os comandos abaixo devem ser executados no WSL2, a partir de `08-Prototipo/sistema-kanban`.

### 6.1 Preparar o ambiente

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Editar `.env`, substituir o valor de exemplo de `SECRET_KEY` por um segredo local e definir `FLASK_DEBUG=0` para a demonstracao final. Os demais valores podem permanecer nos padroes locais quando a porta estiver livre e o diretorio for gravavel.

### 6.2 Criar a estrutura e os dados demonstrativos

```bash
flask --app run.py init-db
flask --app run.py seed-demo
```

`init-db` cria as tabelas ausentes sem apagar dados existentes. `seed-demo` solicita, de forma interativa, nome, e-mail, senha e nome do projeto; a senha nao e exibida e somente seu hash e persistido.

### 6.3 Iniciar e acessar

```bash
python run.py
```

Com os valores padrao, abrir `http://localhost:5000` no navegador do Windows. O terminal deve permanecer aberto enquanto a aplicacao estiver em uso. Ao final, encerrar controladamente o servidor com `Ctrl+C`.

## 7. Operacao e Manutencao

### 7.1 Ciclo de operacao

1. Abrir o WSL2 e entrar em `08-Prototipo/sistema-kanban`.
2. Ativar o ambiente com `source .venv/bin/activate`.
3. Confirmar que o `.env` aponta para o banco esperado e mantem `FLASK_DEBUG=0`.
4. Iniciar com `python run.py` e verificar no navegador a pagina de acesso.
5. Encerrar com `Ctrl+C` antes de manutencao, copia ou restauracao do banco.

Os dados confirmados permanecem no arquivo SQLite entre paradas e reinicializacoes. Nao e necessario executar `seed-demo` a cada inicio; os comandos de inicializacao podem ser repetidos sem remover os dados ja existentes.

### 7.2 Backup e restauracao

O backup previsto e local e manual:

1. Encerrar a aplicacao com `Ctrl+C` para impedir escritas durante a copia.
2. Identificar no `DATABASE_URL` o arquivo SQLite em uso.
3. Copiar esse arquivo para um diretorio separado, protegido e identificado com data e hora.
4. Preservar as mesmas restricoes de acesso aplicadas ao banco original.

Para restaurar, manter a aplicacao parada, guardar separadamente o banco atual se ele ainda for necessario e repor a copia no caminho definido por `DATABASE_URL`. Depois, iniciar a aplicacao e verificar manualmente autenticacao, acesso a um quadro e presenca dos dados esperados.

### 7.3 Logs, verificacao e manutencao

- As requisicoes, mensagens de inicializacao e erros sao observados no terminal do processo Flask; esta infraestrutura nao configura agregacao de logs.
- A disponibilidade e verificada abrindo `http://localhost:5000` e realizando uma operacao de leitura. Nao ha monitoramento, alerta ou verificacao externa.
- Dependencias devem ser atualizadas de forma controlada: alterar as versoes fixadas, recriar ou atualizar a `.venv` e executar os cenarios descritos em [[08-Prototipo/Cenarios-de-Teste-do-Sistema|Cenarios de Teste do Sistema]] antes de aceitar a mudanca.
- O espaco livre deve ser conferido antes de cargas, atualizacoes e copias do banco.
- O `.env`, o banco e suas copias devem ser acessiveis somente ao responsavel pela demonstracao e nao devem ser enviados no pacote quando contiverem segredos ou dados reais.

## 8. Limitacoes e Recuperacao

A infraestrutura possui uma unica instancia Flask e um unico arquivo SQLite. Nao ha balanceamento, redundancia, replicacao, alta disponibilidade, escalabilidade horizontal, recuperacao automatica, SLA ou certificacao. Escritas no SQLite sao coordenadas no mesmo armazenamento local, o que e coerente com a carga academica, mas nao constitui uma arquitetura distribuida.

Em uma falha comum do processo, a recuperacao prevista e encerrar eventual instancia remanescente, iniciar novamente `python run.py` e verificar os dados confirmados no SQLite. Se o arquivo estiver indisponivel ou corrompido, a recuperacao depende da ultima copia local valida descrita na Secao 7.2. Operacoes ainda nao confirmadas no momento da falha podem precisar ser repetidas.

Uma futura exposicao publica exigiria um projeto de infraestrutura diferente, incluindo ao menos servidor de aplicacao apropriado, HTTPS, gestao de segredos, politicas de backup, registros persistentes, monitoramento e dimensionamento medido. Esses elementos nao foram implementados e nao fazem parte do Prototipo 1.0.

## 9. Atendimento a Rubrica

| Criterio | Evidencia neste documento |
| --- | --- |
| Hardware necessario a implantacao informado | A Secao 3 apresenta processador, memoria, armazenamento, rede e dispositivos de operacao, identificando os valores minimos como suposicoes academicas. |
| Software necessario a implantacao informado | A Secao 4 registra plataforma, runtime, navegador, ferramentas, banco e dependencias com suas versoes ou condicoes. |
| Servicos necessarios a implantacao informados | A Secao 5 classifica Flask, SQLite e HTTP local e explicita quais servicos externos nao sao necessarios. As Secoes 6 a 8 descrevem implantacao, operacao, manutencao, limitacoes e recuperacao. |
