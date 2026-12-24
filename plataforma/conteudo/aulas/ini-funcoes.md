Você calculou o custo de uma festa. Na semana seguinte aparece outra festa, depois mais uma. Copiar e colar o mesmo cálculo toda vez dá trabalho, e um erro copiado se espalha. A solução é dar um nome ao cálculo e reutilizá-lo. Isso é uma **função**.

## Você já usa funções
`print` e `round` são funções prontas. Você entrega algo dentro dos parênteses e elas fazem o trabalho. Agora vai criar as suas.

## Criando uma função
```python
def dobro(numero):
    return numero * 2

print(dobro(5))
print(dobro(40))
```
```saida
10
80
```
Vamos por partes:

- `def` avisa que você está **definindo** uma função.
- `dobro` é o nome que você escolheu.
- `numero` é o **parâmetro**: um nome para o valor que vai chegar.
- Os dois-pontos `:` abrem o bloco da função.
- Os **4 espaços** no começo da linha mostram o que está dentro dela. Isso se chama **indentação** e é obrigatório.
- `return` **devolve** o resultado para quem chamou.

Criar a função não executa nada. Ela só roda quando é **chamada**: `dobro(5)`.

## return não é print
Essa é a confusão mais comum de quem começa.

- `print` mostra o valor na tela, e só.
- `return` entrega o valor para o programa, que pode guardar, somar ou mostrar.

```python
def soma(a, b):
    return a + b

total = soma(2, 3)
print(total * 10)
```
```saida
50
```
Pense em um restaurante. O `return` é o garçom trazendo o prato até você. O `print` é ver a foto do prato na parede. Se a função só tivesse `print`, `total` valeria `None`, que significa "nada", e a multiplicação daria erro.

> Quando o Python encontra um `return`, a função termina ali. O que vier depois não roda.

## Mais de um parâmetro
Separe com vírgula. Os valores chegam na mesma ordem em que você escreve.
```python
def area(largura, altura):
    return largura * altura

print(area(3, 5))
```
```saida
15
```
## Valor padrão
Um parâmetro pode ter um valor que será usado quando ninguém informar outro.
```python
def entrada(preco, taxa=10):
    return preco + taxa

print(entrada(50))
print(entrada(50, 0))
```
```saida
60
50
```
Na primeira chamada, `taxa` valeu 10. Na segunda, você informou 0. Os parâmetros com valor padrão ficam sempre **no final** da lista.

Você também pode escrever o nome do parâmetro na chamada, para deixar claro: `entrada(50, taxa=0)`.

## Erros comuns
```erro
def dobro(numero)        # faltaram os dois-pontos: SyntaxError
def dobro(numero):
return numero * 2        # faltaram os 4 espaços: IndentationError
dobro()                  # faltou o valor: TypeError
```
## Resumo
- `def nome(parametros):` cria a função, e o conteúdo fica com 4 espaços.
- `return` devolve o resultado.
- `parametro=valor` define um valor padrão.
=== EXEMPLO ===
**O problema:** um estacionamento cobra 12 reais pela entrada e mais 5 reais por hora. Clientes com carro grande pagam uma taxa extra, mas a maioria não paga. O caixa precisa calcular isso dezenas de vezes por dia.

## Como pensar
1. O que muda em cada cliente? As horas e a taxa extra. Esses são os parâmetros.
2. A maioria não paga taxa extra, então o valor padrão dela é 0.
3. A conta é: entrada, mais horas vezes 5, mais a taxa.
4. O caixa vai usar o valor, então a função **devolve** com `return`.

## O código
```python
def estacionamento(horas, extra=0):
    return 12 + horas * 5 + extra

print(estacionamento(2))
print(estacionamento(2, 8))
```
```saida
22
30
```
=== EXERCICIO ===
A loja virtual **Tudo Aqui** perde vendas porque o preço final só aparece no último passo da compra. Você vai criar a função que calcula esse preço logo na página do produto.

O preço final é o preço do produto, **menos o desconto em porcentagem**, **mais o frete**. O desconto vale só para o produto, não para o frete.

## O que fazer
Crie a função `preco_final(preco, desconto=0, frete=15)`, que **devolve** o valor a pagar.
```texto
preco_final(200)         → 215   (sem desconto, frete de 15)
preco_final(200, 10)     → 195   (desconto de 10%, frete de 15)
preco_final(200, 10, 0)  → 180   (desconto de 10%, frete grátis)
```
