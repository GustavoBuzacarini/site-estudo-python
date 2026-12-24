"""Explicação simples de cada solução, mostrada junto com o resultado do exercício."""

EXPLICACOES = {
    "ini-print": [
        "Cada `print` escreve uma linha na tela, por isso são dois.",
        "As aspas dizem ao Python que aquilo é um texto, e não um comando."],
    "ini-variaveis": [
        "`nome` guarda um texto (com aspas) e `horas` guarda um número (sem aspas).",
        "O `f` antes das aspas faz o Python trocar `{nome}` e `{horas}` pelos valores guardados."],
    "ini-operadores": [
        "`minutos // 60` conta quantas horas inteiras cabem. Em 135 minutos cabem 2.",
        "`minutos % 60` é o que sobra: 15.",
        "A vírgula no `return` devolve os dois valores juntos, em uma tupla."],
    "ini-if": [
        "O Python testa de cima para baixo e para na primeira condição verdadeira. Por isso a maior nota vem primeiro.",
        "No `elif` não é preciso escrever \"menor que 7\": se fosse 7 ou mais, a função já teria terminado.",
        "O último `return` só é alcançado quando nenhuma condição serviu."],
    "ini-for": [
        "`total` começa em 0 e vai acumulando a soma.",
        "`range(1, n + 1)` vai de 1 até `n`. Sem o `+ 1`, o `n` ficaria de fora.",
        "`i % 2 == 0` é verdadeiro só para números pares.",
        "O `return` fica fora do `for`, para devolver a soma só depois da última volta."],
    "ini-while": [
        "`dia = total = 0` cria as duas variáveis com o valor 0.",
        "O laço repete enquanto o total ainda não chegou na meta.",
        "A cada volta passa um dia, e nele você faz `dia` exercícios. Por isso `total += dia`.",
        "Se a meta é 0, o laço nem começa e a resposta é 0."],
    "ini-listas": [
        "`min` e `max` acham o menor e o maior valor da lista.",
        "`sum(numeros) / len(numeros)` é a média: a soma dividida pela quantidade.",
        "As vírgulas no `return` devolvem os três valores em uma tupla."],
    "ini-dicionarios": [
        "`total = {}` cria um dicionário vazio: a chave será a palavra e o valor, a contagem.",
        "`total.get(p, 0)` pega a contagem atual, ou 0 se a palavra ainda não apareceu.",
        "Somamos 1 e guardamos de volta na mesma chave."],
    "ini-strings": [
        "`.lower()` deixa tudo minúsculo e `.replace(' ', '')` tira os espaços.",
        "`limpo[::-1]` é o texto de trás para frente.",
        "A comparação com `==` já dá `True` ou `False`, então não precisa de `if`."],
    "ini-funcoes": [
        "`desconto=0` é o valor padrão: `preco_final(50)` funciona sem informar o desconto.",
        "`preco * desconto / 100` calcula quanto vale o desconto. Em 200 com 10%, são 20.",
        "O `return` devolve o preço menos esse valor."],
    "int-comprehension": [
        "Leia da direita para a esquerda: para cada `n` em `nomes`, se tiver 5 letras ou mais, guarde `n.upper()`.",
        "É o mesmo que um `for` com `if` e `append`, só que em uma linha."],
    "int-excecoes": [
        "O Python tenta fazer a conta que está dentro do `try`.",
        "Se `b` for zero, acontece um `ZeroDivisionError` e o programa pula para o `except`, sem quebrar.",
        "Usar o nome exato do erro evita esconder outros problemas sem querer."],
    "int-classes": [
        "`__init__` roda quando você escreve `Conta()` e cria o saldo inicial.",
        "`self` é a própria conta. Assim, cada conta tem o seu saldo.",
        "Em `sacar`, o teste vem antes da subtração: se faltar dinheiro, devolve `False` e nada muda."],
    "int-arquivos": [
        "O modo `'w'` abre o arquivo para escrever, e o `with` fecha sozinho no final.",
        "`encoding='utf-8'` garante que os acentos funcionem no Windows.",
        "`json.dump` grava e `json.load` lê.",
        "Se o arquivo não existe, o `except` devolve um dicionário vazio em vez de quebrar."],
    "int-tipagem": [
        "`notas: list[float]` diz que a função espera uma lista de números com vírgula.",
        "`-> float` diz que ela devolve um número com vírgula.",
        "`if not notas` é verdadeiro quando a lista está vazia. Sem isso, a conta dividiria por zero."],
    "int-testes": [
        "O nome começa com `test_` porque é assim que o `pytest` encontra os testes.",
        "O `assert` não faz nada se a condição for verdadeira e dá erro se for falsa.",
        "São dois testes porque uma função que sempre diz `True` passaria no teste do par. O do ímpar pega esse defeito."],
    "int-decoradores": [
        "`dobrar` recebe uma função `f` e devolve outra, chamada `nova`.",
        "`*args, **kwargs` aceita qualquer argumento e repassa para a função original.",
        "`nova` chama a original e multiplica o resultado por 2.",
        "`@dobrar` acima de `soma` é um atalho para `soma = dobrar(soma)`."],
    "int-git": [
        "`git init` transforma a pasta em um repositório.",
        "`git add .` escolhe todos os arquivos para o próximo commit. O ponto significa \"esta pasta\".",
        "`git commit -m` grava essa versão com uma mensagem.",
        "`git switch -c estudos` cria o branch e já entra nele. O `-c` vem de \"create\", criar."],
    "dif-geradores": [
        "O terceiro número do `range` é o passo: com `tamanho` 2, `i` vale 0, 2, 4...",
        "`texto[i:i + tamanho]` corta um pedaço. No fim do texto, o pedaço pode ser menor.",
        "`yield` entrega um pedaço por vez, sem guardar todos na memória."],
    "dif-async": [
        "`async def` cria uma função que sabe esperar sem travar o programa.",
        "`await` marca o ponto da espera. Enquanto isso, outras tarefas podem andar.",
        "Depois da espera, a função continua e devolve o texto."],
    "dif-gather": [
        "`[buscar(n) for n in nomes]` prepara uma chamada para cada nome, mas ainda não espera nenhuma.",
        "O `*` abre a lista, porque o `gather` recebe as chamadas separadas.",
        "`asyncio.gather` roda todas juntas: 8 buscas de 0,2 segundo levam cerca de 0,2 segundo no total, e não 1,6."],
    "dif-fastapi": [
        "`app = FastAPI()` cria a aplicação.",
        "`@app.get('/saude')` liga a função de baixo ao endereço `/saude`. O dicionário devolvido vira JSON.",
        "`@app.post('/perguntas')` recebe dados: `dados: dict` é o JSON que a pessoa enviou."],
    "dif-pydantic": [
        "`Pergunta(BaseModel)` descreve como o pedido deve ser: um campo `texto`, do tipo `str`.",
        "Com `p: Pergunta`, o FastAPI confere o pedido sozinho e recusa o que vier errado.",
        "Depois disso, é só usar `p.texto`."],
    "dif-docker": [
        "`FROM` escolhe a base: um Linux pequeno que já tem Python.",
        "`WORKDIR /app` define a pasta de trabalho dentro da imagem.",
        "`requirements.txt` é copiado antes do resto para o Docker reaproveitar a instalação quando só o seu código mudar.",
        "`CMD` é o que roda ao iniciar. O `0.0.0.0` permite acessar a API de fora do contêiner."],
}
