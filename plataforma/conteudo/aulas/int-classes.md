Pense em um jogador de um jogo: ele tem nome, vida e pontos, e também **faz** coisas, como atacar e se curar. Guardar isso em variáveis soltas vira bagunça quando há dez jogadores. Uma **classe** junta os dados e as ações que pertencem à mesma coisa.

## Molde e objeto
A classe é a **forma de bolo**. O objeto é o **bolo**. Com uma forma, você faz quantos bolos quiser, e cada um pode ter uma cobertura diferente.
```python
class Jogador:
    def __init__(self, nome):
        self.nome = nome
        self.vida = 100

ana = Jogador("Ana")
leo = Jogador("Leo")
leo.vida = 60
print(ana.nome, ana.vida)
print(leo.nome, leo.vida)
```
```saida
Ana 100
Leo 60
```
Mudar a vida do Leo não afetou a da Ana. Cada objeto tem os seus próprios dados.

## Entendendo cada parte
- `class Jogador:` cria o molde. Por convenção, o nome começa com letra maiúscula.
- `__init__` roda sozinho quando você cria o objeto com `Jogador("Ana")`. Serve para preparar os dados iniciais. São dois sublinhados de cada lado.
- `self` é **o próprio objeto**. Em `ana`, `self` é a Ana. Em `leo`, é o Leo.
- `self.nome` é um **atributo**: um dado guardado no objeto.

## Métodos: o que o objeto faz
Uma função dentro da classe se chama **método**. O primeiro parâmetro é sempre `self`, mas você não o informa na chamada.
```python
class Jogador:
    def __init__(self, nome):
        self.nome = nome
        self.vida = 100

    def levar_dano(self, dano):
        self.vida -= dano
        if self.vida < 0:
            self.vida = 0

    def esta_vivo(self):
        return self.vida > 0

ana = Jogador("Ana")
ana.levar_dano(130)
print(ana.vida)
print(ana.esta_vivo())
```
```saida
0
False
```
Quando você escreve `ana.levar_dano(130)`, o Python entende `levar_dano(ana, 130)`. É assim que `self` recebe o objeto certo.

Repare em uma vantagem: a regra "a vida não fica negativa" está em um só lugar. Quem usa a classe não precisa se lembrar dela.

## Guardando uma coleção dentro do objeto
Um atributo pode ser uma lista ou um dicionário. Crie essa coleção dentro do `__init__`, para que cada objeto tenha a sua.
```python
class Playlist:
    def __init__(self):
        self.musicas = []

    def adicionar(self, musica):
        self.musicas.append(musica)

    def total(self):
        return len(self.musicas)

p = Playlist()
p.adicionar("Aquarela")
print(p.total())
```
```saida
1
```
## Erros comuns
- Esquecer o `self` nos parâmetros: dá `TypeError`.
- Escrever `vida = 100` em vez de `self.vida = 100`. Sem `self`, o valor some quando o método termina.
- Criar a lista fora do `__init__`. Todos os objetos passariam a dividir a mesma lista.

## Quando usar uma classe
Quando há **dados que andam juntos** e **ações sobre eles**. Se for só um cálculo, uma função basta.

## Resumo
- Classe é o molde, e objeto é o que você cria com ele.
- `__init__` prepara os dados iniciais.
- `self.algo` guarda e lê os dados daquele objeto.
=== EXEMPLO ===
**O problema:** uma biblioteca quer controlar os exemplares de cada livro. Só pode emprestar se houver exemplar disponível, e o atendente precisa saber na hora se o empréstimo deu certo.

## Como pensar
1. Que dados pertencem a um livro? O título e a quantidade disponível. São os atributos.
2. Que ações existem? Emprestar e devolver. São os métodos.
3. Emprestar pode falhar. Testo antes: se não houver exemplar, devolvo `False` e não mudo nada. Se houver, diminuo 1 e devolvo `True`.

## O código
```python
class Livro:
    def __init__(self, titulo, disponiveis):
        self.titulo = titulo
        self.disponiveis = disponiveis

    def emprestar(self):
        if self.disponiveis == 0:
            return False
        self.disponiveis -= 1
        return True

    def devolver(self):
        self.disponiveis += 1

livro = Livro("Dom Casmurro", 1)
print(livro.emprestar())
print(livro.emprestar())
livro.devolver()
print(livro.disponiveis)
```
```saida
True
False
1
```
=== EXERCICIO ===
A loja virtual **Tudo Aqui** quer refazer o carrinho de compras. No sistema atual, dois clientes ao mesmo tempo acabam vendo os produtos um do outro. Com uma classe, **cada cliente terá o seu próprio carrinho**.

## O que fazer
Crie a classe `Carrinho` com um dicionário `itens`, que começa vazio e liga o nome do produto ao preço. Ela precisa de três métodos:

- `adicionar(nome, preco)`: coloca o produto no carrinho.
- `remover(nome)`: tira o produto e devolve `True`. Se ele não estiver no carrinho, devolve `False` e não muda nada.
- `total()`: devolve a soma dos preços, ou 0 se estiver vazio.

```texto
c = Carrinho()
c.adicionar("livro", 40)
c.adicionar("caneta", 5)
c.total()            → 45
c.remover("livro")   → True
c.remover("mesa")    → False
c.total()            → 5
```
> Para tirar uma chave de um dicionário, use `del dicionario[chave]`. Para ver só os valores, use `dicionario.values()`.
