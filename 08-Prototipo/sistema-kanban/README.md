# Sistema Kanban - Prototipo 1.0

Prototipo web descrito em [[../Plano-de-Implementacao|Plano de Implementacao]]. A aplicacao oferece cadastro, autenticacao, sessao, consulta aos projetos dos quais o usuario participa e gerenciamento de quadros, alem dos comandos administrativos para preparar a persistencia.

## Requisitos

- WSL com Python 3.12 e suporte a `venv`
- Navegador no Windows

## Preparacao

Na pasta `08-Prototipo/sistema-kanban`:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Edite `.env` e substitua `SECRET_KEY` por uma chave local. O arquivo `.env`, a `.venv`, a instancia SQLite e demais dados locais nao sao versionados.

Crie as tabelas e prepare uma conta participante para a demonstracao:

```bash
flask --app run.py init-db
flask --app run.py seed-demo
```

Os dois comandos podem ser repetidos sem apagar ou duplicar os mesmos dados.

## Execucao

```bash
source .venv/bin/activate
python run.py
```

Abra `http://localhost:5000` no navegador do Windows. Para confirmar a persistencia do ambiente, encerre com `Ctrl+C`, execute novamente os dois comandos acima e recarregue a pagina.

As configuracoes `FLASK_HOST`, `FLASK_PORT` e `FLASK_DEBUG` controlam o modo de execucao local. `DATABASE_URL` define o arquivo SQLite usado pela aplicacao.

## Persistencia e dados demonstrativos

Com a `.venv` ativa, as tabelas tambem podem ser criadas novamente sem apagar dados existentes:

```bash
flask --app run.py init-db
```

Prepare interativamente uma conta, um projeto e a participacao entre eles. A senha nao e exibida e somente seu hash e armazenado:

```bash
flask --app run.py seed-demo
```

Para associar outra conta e outro projeto que ja existam:

```bash
flask --app run.py associar-usuario
```

Os tres comandos podem ser repetidos. Tabelas, contas, projetos e participacoes existentes sao preservados e nao sao duplicados pelos mesmos dados de entrada.

### Carga manual de qualidade

Para preparar o ambiente isolado da Etapa 9, gere por padrao 300 cartoes, 1.000 movimentacoes e cinco contas participantes:

```bash
flask --app run.py carga-demo
```

O comando solicita uma unica senha, sem exibi-la, para estas contas reservadas:

- `carga.etapa9.usuario1@example.invalid`
- `carga.etapa9.usuario2@example.invalid`
- `carga.etapa9.usuario3@example.invalid`
- `carga.etapa9.usuario4@example.invalid`
- `carga.etapa9.usuario5@example.invalid`

Os dados ficam no projeto e no quadro identificados pelo prefixo `[CARGA ETAPA 9]`. Ao repetir o comando, somente o quadro de carga anterior e recriado; outros dados demonstrativos permanecem inalterados. Para uma carga menor, use `--cartoes` entre 1 e 300 e `--movimentacoes` entre 0 e 1.000.

## Acesso e participacao

Crie contas pela pagina `/cadastro` e entre pela pagina `/login`. A pagina protegida `/projetos` mostra somente os projetos associados a conta autenticada. Contas novas iniciam sem participacoes; use `associar-usuario` para conceder acesso a um projeto existente.

O encerramento da sessao e realizado pelo botao `Sair`. Depois dele, uma nova autenticacao e exigida para acessar `/projetos`.

## Gerenciamento de quadros

Em `/projetos`, acesse os quadros de um projeto participante. A aplicacao permite listar, criar, consultar, editar e excluir quadros. Cada quadro novo recebe, na mesma transacao, exatamente as colunas `A Fazer`, `Fazendo` e `Feito`.

A exclusao apresenta uma pagina de confirmacao que identifica o quadro e remove em cascata seus dados vinculados. Todas as operacoes voltam a verificar a participacao do usuario no projeto.

## Raias e limite WIP

Em um quadro, use `Configuracoes` para listar, criar, editar e excluir raias e para definir o limite WIP de cada coluna. Novas raias sao adicionadas ao fim; depois de uma exclusao, a ordem restante e compactada. Raias vinculadas a cartoes ou ao historico nao podem ser excluidas.

O limite pode ficar vazio ou receber um inteiro maior ou igual a zero. Quando configurado, um chip no canto do cabecalho mostra `quantidade/limite` e a coluna apresenta um aviso quando a quantidade atinge ou ultrapassa o valor, sem bloquear operacoes. Quando vazio, o cabecalho mostra somente o nome da coluna.

## Gerenciamento de cartoes

No quadro, cada combinacao de raia e coluna oferece a acao `Novo cartao`. O formulario exige identificador unico no quadro, nome, responsavel participante do projeto, data limite valida, prioridade baixa, media ou alta e descricao. O cartao criado pode ser consultado, editado e excluido.

A criacao registra a posicao inicial no historico na mesma transacao. A exclusao exige confirmacao e remove em cascata esse historico.

## Movimentacao de cartoes

Nos detalhes do cartao, a acao `Mover para` permite selecionar explicitamente outra coluna, outra raia ou ambas. No quadro, tambem e possivel arrastar o cartao para a celula de destino. As duas formas usam a mesma operacao no servidor, que atualiza a posicao e registra o historico na mesma transacao sem alterar os demais dados do cartao.

Movimentos para a posicao atual sao rejeitados. Quando o destino atinge ou ultrapassa o limite WIP, o movimento permanece valido e a aplicacao apresenta o aviso com a quantidade e o limite.

## Metricas de fluxo

Em um quadro, use `Metricas` para consultar um periodo inclusivo. O painel mostra o throughput de cartoes cuja primeira entrada em `Feito` ocorreu no periodo, o WIP atual em `Fazendo` e os cycle times e lead times dos cartoes concluidos apresentados. Os calculos usam o historico persistido e identificam a ausencia de eventos necessarios como `Sem dados suficientes`.

## Estrutura

- `app/apresentacao`: rotas e controladores Flask.
- `app/servicos`: servicos de aplicacao e regras de negocio.
- `app/repositorios`: acesso a persistencia.
- `app/templates`: apresentacao Jinja renderizada no servidor.
- `app/static`: CSS e JavaScript de melhoria progressiva.
- `app/config.py`: configuracao carregada do ambiente.
- `app/extensions.py`: extensoes Flask sem acoplamento a uma instancia global da aplicacao.
