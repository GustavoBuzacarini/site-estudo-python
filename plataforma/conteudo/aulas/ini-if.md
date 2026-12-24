Até aqui seus programas fazem sempre a mesma coisa. Na vida real, o caminho depende da situação: se o saldo é suficiente, aprova a compra; senão, recusa. Para tomar decisões, o Python usa `if`, `elif` e `else`.

## Perguntas de sim ou não
Toda decisão começa com uma **condição**: uma pergunta cuja resposta é `True` (verdadeiro) ou `False` (falso).
```python
idade = 20
print(idade >= 18)
print(idade == 30)
```
```saida
True
False
```
| Operador | Significado |
|---|---|
| `==` | igual a |
| `!=` | diferente de |
| `>` e `<` | maior que, menor que |
| `>=` e `<=` | maior ou igual, menor ou igual |

> Um `=` **guarda** um valor. Dois `==` **comparam** dois valores.

## if: só faça se for verdade
```python
saldo = 50
if saldo < 100:
    print("Saldo baixo")
print("Fim")
```
```saida
Saldo baixo
Fim
```
A linha com 4 espaços pertence ao `if` e só roda quando a condição é verdadeira. `print("Fim")` está fora, então roda sempre.

## else: caso contrário
```python
estoque = 0
if estoque > 0:
    print("Comprar")
else:
    print("Esgotado")
```
```saida
Esgotado
```
## elif: mais de duas opções
`elif` significa "senão, se". O Python testa de cima para baixo e **para na primeira condição verdadeira**.
```python
hora = 14
if hora < 12:
    print("Bom dia")
elif hora < 18:
    print("Boa tarde")
else:
    print("Boa noite")
```
```saida
Boa tarde
```
Quando chegamos ao `elif`, já sabemos que a hora não é menor que 12. Por isso não é preciso escrever isso de novo.

A **ordem** importa. Se `hora < 18` viesse primeiro, 8 da manhã receberia "Boa tarde".

## Juntando condições
- `and`: as duas precisam ser verdadeiras.
- `or`: basta uma ser verdadeira.
- `not`: inverte a resposta.

```python
idade = 16
com_responsavel = True
if idade >= 18 or com_responsavel:
    print("Pode entrar")
```
```saida
Pode entrar
```
## if dentro de funções
Como o `return` encerra a função, dá para sair assim que souber a resposta.
```python
def faixa(idade):
    if idade < 12:
        return "criança"
    if idade < 18:
        return "adolescente"
    return "adulto"

print(faixa(15))
```
```saida
adolescente
```
## Erros comuns
```erro
if idade = 18:      # um só sinal de igual: SyntaxError
if idade >= 18      # faltaram os dois-pontos: SyntaxError
if idade => 18:     # a ordem certa é >=: SyntaxError
```
Outro erro frequente é o do **limite**. "A partir de 18" inclui o 18, então é `>= 18`. "Mais de 18" não inclui, então é `> 18`. Teste sempre o valor exato do limite.

## Resumo
- `if` testa, `elif` testa outra opção e `else` cobre o resto.
- O Python para na primeira condição verdadeira.
- Confira se o limite entra ou não na regra.
=== EXEMPLO ===
**O problema:** um cinema cobra 40 reais. Crianças de até 12 anos e pessoas a partir de 60 pagam metade. Às quartas, todo mundo paga 15 reais, sem outro desconto. O caixa vive errando.

## Como pensar
1. O preço depende de duas informações: a idade e se é quarta. São os dois parâmetros.
2. Qual regra vence as outras? A da quarta, então ela vem primeiro.
3. Depois, criança **ou** pessoa idosa paga metade. "Até 12" é `<= 12` e "a partir de 60" é `>= 60`.
4. Quem sobrou paga inteira.

## O código
```python
def ingresso(idade, quarta):
    if quarta:
        return 15
    elif idade <= 12 or idade >= 60:
        return 20
    else:
        return 40

print(ingresso(30, True))
print(ingresso(12, False))
print(ingresso(30, False))
```
```saida
15
20
40
```
Repare que o teste usou a idade 12, bem no limite da regra.
=== EXERCICIO ===
O restaurante **Sabor de Casa** começou a entregar em domicílio, e cada atendente cobra um frete diferente. Os clientes reclamam. O dono definiu a regra e pediu para você colocá-la no sistema:

- Pedidos **a partir de 200 reais** têm frete grátis, em qualquer distância.
- Até **5 km**, o frete é 8 reais.
- Até **15 km**, o frete é 15 reais.
- Acima disso, o frete é 25 reais.

## O que fazer
Complete `calcular_frete(valor, distancia)`, que devolve o valor do frete.
```texto
calcular_frete(250, 30)  → 0
calcular_frete(80, 5)    → 8
calcular_frete(80, 12)   → 15
calcular_frete(80, 20)   → 25
```
