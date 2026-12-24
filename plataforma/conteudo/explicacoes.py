"""Explicação simples de cada solução, mostrada junto com o resultado do exercício."""

EXPLICACOES = {
    "ini-print": [
        "Cada `print` escreve uma linha, por isso são cinco.",
        "`\"-\" * 20` repete o tracinho 20 vezes.",
        "A vírgula junta o texto e o número, colocando um espaço entre eles.",
        "`8 + 5` está fora das aspas, então o Python faz a conta e mostra 13."],
    "ini-variaveis": [
        "`cliente` guarda um texto, com aspas. `pedido` e `minutos` guardam números, sem aspas.",
        "O `f` antes das aspas faz o Python trocar cada nome entre chaves pelo valor guardado.",
        "Para avisar outro cliente, basta mudar as três primeiras linhas."],
    "ini-operadores": [
        "`convidados * 8` dá 1096 salgados.",
        "`salgados // 12` responde quantas caixas cheias cabem: 91.",
        "`salgados % 12` é o que ainda falta depois das caixas: 4 avulsos.",
        "O custo soma as duas partes. A multiplicação acontece antes da soma, então não precisa de parênteses.",
        "`round(..., 2)` deixa o valor por convidado com centavos."],
    "ini-funcoes": [
        "`desconto=0` e `frete=15` são valores padrão, usados quando ninguém informa outro.",
        "`preco * desconto / 100` transforma a porcentagem em reais. Em 200 com 10%, são 20.",
        "O frete é somado depois do desconto, por isso não recebe desconto.",
        "O `return` entrega o valor para o site usar onde quiser."],
    "ini-if": [
        "O Python para na primeira condição verdadeira. O frete grátis vence as outras regras, então vem primeiro.",
        "`>= 200` inclui o 200, e `<= 5` inclui o 5. É assim que \"a partir de\" e \"até\" viram código.",
        "No segundo `elif`, já sabemos que a distância passou de 5, então não é preciso repetir.",
        "O `else` cobre tudo o que sobrou: mais de 15 km."],
    "ini-for": [
        "`total` começa em 0, antes do laço, e acumula a comissão.",
        "A cada volta, `venda` recebe o próximo valor da lista.",
        "O `if` deixa de fora as vendas menores que 100.",
        "O `return` fica alinhado com o `for`. Assim, só roda depois da última venda."],
    "ini-while": [
        "Não sabemos quantos meses serão, por isso usamos `while` e não `for`.",
        "`saldo < meta` é a condição para **continuar**. Ao chegar à meta, o laço para.",
        "A ordem dentro do laço segue o enunciado: primeiro o depósito, depois o rendimento de 1%.",
        "`meses` conta as voltas. Se a meta é 0, o laço nem começa e a resposta é 0."],
    "ini-listas": [
        "`t < 2 or t > 8` é verdadeiro para quem está fora da faixa. O 2 e o 8 não entram, porque são aceitos.",
        "`fora` é um contador: soma 1 a cada medida ruim.",
        "A média é `sum` dividido por `len`, arredondada com `round`.",
        "As vírgulas no `return` devolvem os quatro valores em uma tupla."],
    "ini-dicionarios": [
        "`totais` liga cada produto à sua soma.",
        "`for produto, quantidade in vendas` separa cada par em duas variáveis.",
        "`totais.get(produto, 0)` pega a soma atual, ou 0 se o produto ainda não apareceu.",
        "Sem vendas, o laço não roda e o dicionário volta vazio."],
    "ini-strings": [
        "`split(\";\")` transforma o texto em uma lista de pedaços.",
        "`strip().lower()` tira os espaços das pontas e deixa tudo minúsculo.",
        "`\"@\" in email` descarta telefones e pedaços vazios de uma vez só.",
        "`append` mantém a ordem original."],
    "int-comprehension": [
        "Leia assim: o nome em maiúsculas, para cada `p` em `produtos`, se ele for barato e tiver estoque.",
        "`and` exige as duas condições. Um produto esgotado fica de fora, mesmo barato.",
        "É o mesmo que um `for` com `if` e `append`, só que em uma linha."],
    "int-excecoes": [
        "O `try` está dentro do `for`. Assim, uma célula ruim não impede a leitura das outras.",
        "`float(\"a confirmar\")` levanta `ValueError`, e o programa pula para o `except`.",
        "Quando a conversão falha, a soma não acontece. Por isso `total` nunca fica errado.",
        "Informar `ValueError` evita esconder outros problemas sem querer."],
    "int-classes": [
        "`__init__` roda quando você escreve `Carrinho()` e cria um dicionário novo para cada cliente.",
        "`self` é o próprio carrinho. É ele que impede que os clientes se misturem.",
        "`remover` testa antes de apagar. Sem isso, `del` daria `KeyError`.",
        "`self.itens.values()` são só os preços, e `sum` de nada é 0."],
    "int-arquivos": [
        "O modo `\"w\"` abre para escrever, e o `with` fecha o arquivo sozinho.",
        "`encoding=\"utf-8\"` garante que os acentos funcionem no Windows.",
        "`json.dump` grava e `json.load` lê.",
        "O `except` com dois erros cobre o primeiro uso, sem arquivo, e o arquivo estragado."],
    "int-tipagem": [
        "`custos: list[float]` diz que a função espera uma lista de números decimais.",
        "`limite: float = 10.0` junta o tipo e o valor padrão.",
        "`-> bool` avisa que a resposta é `True` ou `False`.",
        "`sum(custos) <= limite` já é verdadeiro ou falso, então não precisa de `if`."],
    "int-testes": [
        "O nome começa com `test_` porque é assim que o `pytest` encontra os testes.",
        "O teste do valor baixo pega a versão que sempre diz sim. O do valor alto pega a que sempre diz não.",
        "O teste do 200 pega a troca de `>=` por `>`, que foi o defeito que cobrou os clientes.",
        "Cada teste tem um nome que conta o que ele confere."],
    "int-decoradores": [
        "`registrar` recebe a função original e devolve `embrulho`.",
        "`*args, **kwargs` aceita qualquer parâmetro e repassa para a original.",
        "`funcao.__name__` é o nome da função em texto, e vai para o histórico.",
        "O `return` dentro do embrulho entrega o resultado original, sem alterar nada.",
        "`@registrar` é um atalho para `transferir = registrar(transferir)`."],
    "int-git": [
        "`git init` transforma a pasta em um repositório.",
        "`git add .` prepara todos os arquivos. O ponto significa \"esta pasta\".",
        "`git commit -m` grava essa versão com uma mensagem.",
        "`git switch -c tela-login` cria o branch e já entra nele. A versão que funciona fica protegida no branch principal."],
    "dif-geradores": [
        "`passo` diz de quanto em quanto os pedaços começam. Com tamanho 4 e sobreposição 2, eles começam em 0, 2 e 4.",
        "A fatia usa `tamanho`, que é maior que o passo. É por isso que o fim de um pedaço se repete no começo do próximo.",
        "No fim do texto, a fatia pode ser menor e não dá erro.",
        "`yield` entrega um pedaço por vez, sem guardar o contrato inteiro cortado na memória."],
    "dif-async": [
        "`async def` cria funções que sabem esperar sem travar o programa.",
        "`await asyncio.sleep(0.01)` imita a demora da internet.",
        "Em `atender`, o `await` faz a função esperar o texto da resposta. Sem ele, viria uma corrotina.",
        "Para usar uma IA de verdade, só `perguntar_ia` mudaria. `atender` continuaria igual."],
    "dif-gather": [
        "A comprehension prepara uma consulta para cada loja, mas ainda não espera nenhuma.",
        "O `*` abre a lista, porque o `gather` recebe as tarefas separadas.",
        "Oito consultas de 0,2 segundo levam cerca de 0,2 segundo no total, e não 1,6.",
        "`zip` junta cada loja ao seu preço, e `min` com `key` escolhe o par de menor preço."],
    "dif-fastapi": [
        "`app = FastAPI()` cria a aplicação.",
        "`@app.get(\"/saude\")` liga a função de baixo ao endereço. O dicionário devolvido vira JSON.",
        "`{pedido_id}` no caminho vira o parâmetro `pedido_id`. Com `int`, o FastAPI recusa o que não for número.",
        "`GET` só lê e `POST` cria. Por isso `/pedidos` recebe os dados com `POST`."],
    "dif-pydantic": [
        "`Pergunta(BaseModel)` descreve como o pedido deve ser. Sem valor padrão, os dois campos são obrigatórios.",
        "Com `pergunta: Pergunta`, o FastAPI confere o pedido antes de chamar a função.",
        "Um pedido incompleto recebe a resposta 422 e nem chega à IA, então não gera custo.",
        "Uma pergunta com texto vazio ainda passaria. Para barrar, use `texto: str = Field(min_length=1)`."],
    "dif-docker": [
        "`FROM` escolhe a base: um Linux pequeno que já tem Python.",
        "`WORKDIR /app` define a pasta de trabalho dentro da imagem.",
        "`requirements.txt` é copiado antes do resto para o Docker reaproveitar a instalação quando só o seu código mudar.",
        "`RUN` acontece ao montar a imagem, e `CMD` acontece ao iniciar o contêiner.",
        "`0.0.0.0` permite acessar a API de fora do contêiner."],
}
