Quase todo programa faz contas: o total do carrinho, a parcela de uma compra, quantas caixas cabem no caminhão. O Python funciona como uma calculadora, com alguns operadores que a calculadora comum não tem.

## Os operadores
| Operador | O que faz | Exemplo | Resultado |
|---|---|---|---|
| `+` | soma | `7 + 2` | `9` |
| `-` | subtrai | `7 - 2` | `5` |
| `*` | multiplica | `7 * 2` | `14` |
| `/` | divide | `7 / 2` | `3.5` |
| `//` | divide e fica só com a parte inteira | `7 // 2` | `3` |
| `%` | dá o resto da divisão | `7 % 2` | `1` |
| `**` | eleva à potência | `7 ** 2` | `49` |

## Divisão inteira e resto: a dupla que mais confunde
Imagine 17 ovos e caixas onde cabem 6. Quantas caixas ficam cheias? E quantos ovos sobram?

- Cabem 2 caixas cheias, porque `6 * 2` é 12. Isso é `17 // 6`.
- Sobram 5 ovos, porque `17 - 12` é 5. Isso é `17 % 6`.

```python
ovos = 17
print(ovos // 6)
print(ovos % 6)
print(ovos / 6)
```
```saida
2
5
2.8333333333333335
```
A divisão comum `/` responde 2,83 caixas, o que não ajuda quem está embalando ovos. Quando a pergunta é "quantos grupos completos?", use `//`. Quando é "quanto sobra?", use `%`.

> `%` não tem relação com porcentagem. Para calcular 10% de um valor, faça `valor * 10 / 100`.

Outro uso clássico é transformar unidades. Em 135 minutos cabem `135 // 60` horas, que são 2, e sobram `135 % 60` minutos, que são 15.

## A ordem das contas
O Python segue a mesma regra da escola: primeiro multiplicação e divisão, depois soma e subtração. Use parênteses para mudar a ordem.
```python
print(2 + 3 * 4)
print((2 + 3) * 4)
```
```saida
14
20
```
## Usando variáveis nas contas
Guarde cada parte em uma variável com nome claro. Fica mais fácil de ler e de encontrar um erro.
```python
preco = 25
quantidade = 3
total = preco * quantidade
print(total)
```
```saida
75
```
## Atalho para atualizar um valor
`x += 5` é o mesmo que `x = x + 5`. Também existem `-=`, `*=` e outros.
```python
saldo = 100
saldo -= 30
print(saldo)
```
```saida
70
```
## Arredondando
`round(valor, casas)` arredonda. Para dinheiro, use 2 casas.
```python
print(round(100 / 3, 2))
```
```saida
33.33
```
## Erros comuns
```erro
10 / 0            # não existe divisão por zero: ZeroDivisionError
2 x 3             # multiplicação é com *: SyntaxError
"10" * 2          # com aspas é texto: resulta em "1010"
```
## Resumo
- `/` dá o valor exato, `//` dá os grupos completos e `%` dá a sobra.
- Multiplicação e divisão vêm antes. Parênteses mudam a ordem.
- `round(valor, 2)` arredonda para centavos.
=== EXEMPLO ===
**O problema:** uma gráfica precisa enviar 250 livros. Cada caixa leva 24 livros e custa 12 reais para enviar. Os livros que não completam uma caixa vão em envelopes, a 4 reais cada. Quanto custa o envio?

## Como pensar
1. Quantas caixas cheias? É uma pergunta de grupos completos: `livros // 24`.
2. Quantos livros sobram? É uma pergunta de resto: `livros % 24`.
3. O custo é o das caixas mais o dos envelopes.

Conferindo no papel: 24 vezes 10 é 240, então são 10 caixas e sobram 10 livros. O custo é `10 * 12 + 10 * 4`, ou seja, 160.

## O código
```python
livros = 250
caixas = livros // 24
sobra = livros % 24
custo = caixas * 12 + sobra * 4

print("Caixas:", caixas)
print("Envelopes:", sobra)
print("Custo:", custo)
```
```saida
Caixas: 10
Envelopes: 10
Custo: 160
```
> Fazer a conta no papel antes ajuda muito. Se o programa der outro número, você sabe que há um erro.
=== EXERCICIO ===
Dona Célia faz festas e contratou você para acabar com o prejuízo dela: às vezes sobra comida, às vezes falta. A próxima festa terá **137 convidados**, e cada um come, em média, **8 salgados**.

O fornecedor vende de dois jeitos: **caixa com 12 salgados por 30 reais** ou **salgado avulso por 3 reais**. Dona Célia compra o máximo de caixas cheias e completa com avulsos.

## O que fazer
A variável `convidados` já está pronta. Calcule e guarde:

- `salgados`: quantos salgados são necessários no total.
- `caixas`: quantas caixas cheias comprar.
- `avulsos`: quantos salgados faltam depois das caixas.
- `custo`: quanto Dona Célia vai pagar ao todo.
- `por_convidado`: o custo dividido pelos convidados, arredondado para 2 casas.

Use os operadores em vez de escrever os resultados prontos. Assim, na próxima festa basta trocar o número de convidados.
