---
title: Registro da Etapa 2
date: 2026-06-21
status: concluida
tags:
  - prototipo
  - implementacao
  - autenticacao
---

# Registro da Etapa 2

## Escopo

Implementacao de cadastro, sessao e acesso por participacao definida na Etapa 2 de [[Plano-de-Implementacao|Plano de Implementacao]]. Nenhuma funcionalidade da Etapa 3 foi iniciada.

## Arquivos alterados

- `sistema-kanban/app/modelos.py`: integracao do usuario ao Flask-Login.
- `sistema-kanban/app/extensions.py`: carregamento do usuario e redirecionamento de acesso anonimo.
- `sistema-kanban/app/apresentacao/routes.py`: rotas `/cadastro`, `/login`, `/logout` e `/projetos`.
- `sistema-kanban/app/servicos/acesso.py`: validacao, hash, autenticacao e autorizacao centralizada por participacao.
- `sistema-kanban/app/repositorios/acesso.py`: consultas de usuarios, projetos e participacoes.
- `sistema-kanban/app/templates/base.html`: navegacao autenticada e mensagens padronizadas.
- `sistema-kanban/app/templates/cadastro.html`: formulario de criacao de conta.
- `sistema-kanban/app/templates/login.html`: formulario de autenticacao.
- `sistema-kanban/app/templates/projetos.html`: lista restrita e estado vazio orientativo.
- `sistema-kanban/app/static/css/app.css`: apresentacao dos formularios, paineis e mensagens.
- `sistema-kanban/README.md`: uso das funcionalidades de acesso e participacao.
- `Plano-de-Implementacao.md`: estado e registro da etapa.

## Decisoes e suposicoes

- A senha deve ser nao vazia e coincidir com a confirmacao. Tamanho e composicao minima nao foram impostos porque os requisitos da etapa nao os definem.
- O cadastro nao autentica automaticamente: a conta e criada, uma confirmacao e apresentada e o usuario segue para o login, conforme o Storyboard 01.
- Contas novas iniciam sem participacoes. A associacao permanece restrita ao comando administrativo `associar-usuario`.
- O acesso por projeto usa uma consulta central que exige a participacao do usuario. Nesta etapa, a unica leitura de projetos e a lista filtrada; ainda nao existem escritas vinculadas a projeto.
- O logout usa `POST`, conforme a regra global para escritas.

## Verificacoes do agente

- Compilacao dos modulos Python concluida.
- Cadastro incompleto rejeitado com erros associados aos campos.
- Cadastro valido persistido com hash Werkzeug, sem senha em texto simples.
- E-mail duplicado, inclusive com diferenca de maiusculas, rejeitado.
- Login incorreto apresentou a mensagem generica `E-mail ou senha invalidos`.
- Login correto abriu somente os projetos associados ao usuario.
- Projeto sem participacao foi omitido da lista e negado pela autorizacao centralizada.
- Conta sem participacao recebeu uma lista vazia com orientacao compreensivel.
- Logout invalidou a sessao e `/projetos` voltou a exigir login.
- `git diff --check` nao encontrou erros de espacos ou formatacao do patch.

## Roteiro de teste manual

Na pasta `08-Prototipo/sistema-kanban`:

```bash
source .venv/bin/activate
flask --app run.py init-db
python run.py
```

1. Abra `http://localhost:5000/cadastro`, envie o formulario vazio e confirme os erros nos quatro campos.
2. Cadastre uma conta com nome, e-mail, senha e confirmacao iguais; confirme o redirecionamento ao login e a mensagem de sucesso.
3. Tente cadastrar novamente o mesmo e-mail, alterando maiusculas e minusculas; confirme a rejeicao.
4. Em `/login`, informe uma senha incorreta; confirme a mensagem generica sem detalhes da conta ou da senha.
5. Entre com as credenciais corretas; confirme que `/projetos` mostra `Nenhum projeto disponivel`.
6. Encerre a aplicacao com `Ctrl+C` e associe a conta a um projeto existente:

```bash
flask --app run.py associar-usuario
python run.py
```

7. Entre novamente e confirme que somente o projeto associado aparece.
8. Use `Sair`, acesse diretamente `http://localhost:5000/projetos` e confirme o redirecionamento ao login.

## Teste manual

Teste manual aprovado pelo usuario em 2026-06-21, sem relato de falhas.

## Resultado

Etapa concluida no commit `e830035`, com a mensagem `etapa 2: implementar cadastro e autenticacao`.
