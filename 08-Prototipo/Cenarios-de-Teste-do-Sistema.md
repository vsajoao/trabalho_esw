# Cenarios de Teste do Sistema

## Objetivo

Definir os cenarios de sucesso que serao demonstrados no video.

## Pre-condicoes

1. Preparar e iniciar a aplicacao conforme [[08-Prototipo/Referencia-do-Codigo|Referencia do Codigo]].
2. No `seed-demo`, criar uma conta participante e um projeto reservados para os testes.
3. Abrir `http://localhost:5000` e executar CT01 a CT06 em sequencia com essa conta.

## Cenarios

### CT01 - Criar Conta e Autenticar

Passos:

1. Em `Criar conta`, cadastrar uma segunda conta com nome, e-mail e senha validos.
2. Sair e fazer login com a conta participante preparada pelo `seed-demo`.
3. Confirmar que a pagina `Projetos` mostra somente os projetos associados a essa conta.

Resultado esperado: usuario autenticado acessa a tela inicial.

### CT02 - Gerenciar Quadro

Passos:

1. No projeto de teste, criar um quadro com nome e descricao.
2. Consultar o quadro e confirmar as colunas `A Fazer`, `Fazendo` e `Feito`.
3. Atualizar nome e descricao e recarregar a pagina.
4. Criar um segundo quadro descartavel, abrir sua confirmacao e exclui-lo.

Resultado esperado: operacoes executadas corretamente.

### CT03 - Gerenciar Raia

Passos:

1. Em `Configuracoes` do quadro mantido no CT02, criar uma raia.
2. Consultar a raia no quadro e na configuracao.
3. Atualizar seu nome e confirmar a mudanca no quadro.
4. Criar uma segunda raia descartavel e exclui-la pela pagina de confirmacao.

Resultado esperado: operacoes executadas corretamente.

### CT04 - Gerenciar Cartao

Passos:

1. Na raia do CT03 e em `A Fazer`, criar um cartao preenchendo identificador, nome, responsavel, data limite, prioridade e descricao.
2. Consultar os detalhes e conferir todos os campos e a posicao.
3. Atualizar nome, responsavel, data limite, prioridade e descricao.
4. Criar um segundo cartao descartavel, abrir sua confirmacao e exclui-lo.

Resultado esperado: operacoes executadas corretamente.

### CT05 - Mover Cartao

Passos:

1. Criar uma segunda raia para movimentacao.
2. Nos detalhes do cartao mantido no CT04, usar `Mover para` para leva-lo de `A Fazer` a `Fazendo`.
3. Mover o mesmo cartao para a segunda raia, mantendo-o em `Fazendo`.
4. Mover o cartao para `Feito` e confirmar sua nova posicao no quadro.

Resultado esperado: cartao aparece na nova posicao.

### CT06 - Limite WIP e Metricas

Passos:

1. Em `Configuracoes`, definir limite WIP zero para `Fazendo` e confirmar o chip e o aviso textual no quadro.
2. Mover o cartao de `Feito` para `Fazendo` e confirmar que o aviso nao bloqueia o movimento.
3. Mover o cartao novamente para `Feito`.
4. Abrir `Metricas`, informar um periodo inclusivo que contenha a criacao e os movimentos e consultar.
5. Confirmar work-in-progress, cycle time, lead time e throughput apresentados com suas definicoes.

Resultado esperado: limites e metricas sao calculados e exibidos.

## Persistencia Final

1. Encerrar a aplicacao com `Ctrl+C` e iniciar novamente com `python run.py`.
2. Fazer login com a conta participante.
3. Consultar o quadro, o cartao e as metricas do mesmo periodo.

Resultado esperado: autenticacao continua funcional e os dados confirmados permanecem persistidos.
