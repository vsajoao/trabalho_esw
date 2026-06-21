# Referencia do Codigo

## Local do Codigo

O codigo do Prototipo 1.0 esta em `08-Prototipo/sistema-kanban`. A pasta possui repositorio Git proprio e instrucoes operacionais em `08-Prototipo/sistema-kanban/README.md`.

## Como Executar

No WSL, a partir de `08-Prototipo/sistema-kanban`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Substituir a `SECRET_KEY` de exemplo em `.env` e executar:

```bash
flask --app run.py init-db
flask --app run.py seed-demo
python run.py
```

A aplicacao fica disponivel por padrao em `http://localhost:5000`. O comando `seed-demo` solicita nome, e-mail, senha e projeto sem exibir a senha. Para associar outra conta a um projeto existente, usar `flask --app run.py associar-usuario`.

## Tecnologias

- Linguagem: Python 3.12.3.
- Apresentacao: Flask 3.1.3, Jinja 3.1.6, HTML renderizado no servidor, CSS proprio e JavaScript simples para drag-and-drop progressivo.
- Autenticacao: Flask-Login 0.6.3 e Werkzeug 3.1.8 para hash de senha.
- Persistencia: SQLite, SQLAlchemy 2.0.51 e Flask-SQLAlchemy 3.1.1.
- Configuracao: python-dotenv 1.2.2 e variaveis descritas em `.env.example`.

As versoes diretas estao fixadas em `requirements.txt`. As versoes acima foram conferidas no ambiente da Etapa 10 em 2026-06-21.

## Licencas

- Flask, Flask-SQLAlchemy, Werkzeug e python-dotenv: licencas BSD.
- Flask-Login e SQLAlchemy: licenca MIT.
- Python e SQLite: componentes de execucao externos ao codigo do prototipo, distribuidos sob suas respectivas licencas.

## Observacoes

- O sistema e um monolito modular em camadas: apresentacao, servicos, repositorios e SQLite.
- Nao ha SPA nem API REST publica; as operacoes de escrita usam formularios `POST` e validacao no servidor.
- Configuracoes dependentes do ambiente ficam em `.env`, que nao e versionado.
- O banco SQLite fica por padrao em `instance/` e tambem nao e versionado.
- Projetos sao preparados por comando administrativo; CRUD de projetos permanece fora do escopo.
- As tres colunas obrigatorias sao criadas com cada quadro e nao possuem CRUD proprio.
- O limite WIP gera aviso, mas nao bloqueia criacao ou movimentacao.
- Criacao e movimentacao de cartoes gravam historico na mesma transacao; as metricas sao calculadas sob demanda a partir desses eventos.
- Os cenarios finais de demonstracao estao em [[08-Prototipo/Cenarios-de-Teste-do-Sistema|Cenarios de Teste do Sistema]].
