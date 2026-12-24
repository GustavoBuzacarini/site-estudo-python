Com `for`, você sabe por onde vai passar: cada item de uma lista. Mas e quando você **não sabe quantas voltas serão**? "Continue guardando dinheiro até conseguir comprar a moto" não diz quantos meses vai levar. Para isso existe o `while`.

## Repetir enquanto for verdade
`while` significa "enquanto". Ele testa uma condição e, se for verdadeira, roda o bloco e testa de novo.
```python
bateria = 30
while bateria > 0:
    print("Bateria em", bateria)
    bateria -= 10
print("Desligou")
```
```saida
Bateria em 30
Bateria em 20
Bateria em 10
Desligou
```
Acompanhe:

1. `bateria` é 30. É maior que 0? Sim. Mostra e diminui para 20.
2. É maior que 0? Sim. Mostra e diminui para 10.
3. É maior que 0? Sim. Mostra e diminui para 0.
4. É maior que 0? Não. O laço termina.

## As três partes de um while
- **Preparar:** criar a variável antes do laço.
- **Testar:** a condição depois do `while`.
- **Atualizar:** mudar a variável dentro do laço.

Se você esquecer de atualizar, a condição nunca fica falsa e o programa não para. É o famoso **laço infinito**.
```erro
bateria = 30
while bateria > 0:
    print("Bateria em", bateria)    # bateria nunca muda: não termina
```
> Aqui na plataforma, um laço infinito é interrompido depois de 5 segundos. No seu terminal, aperte `Ctrl+C`.

## Contando as voltas
Muitas vezes a resposta é justamente **quantas voltas** foram necessárias. Crie um contador começando em 0 e some 1 a cada volta.
```python
populacao = 100
anos = 0
while populacao < 800:
    populacao *= 2
    anos += 1
print(anos)
```
```saida
3
```
A população passa por 200, 400 e 800. Quando chega a 800, a condição `populacao < 800` fica falsa.

## Parando no meio: break
`break` sai do laço na hora. É comum em menus e quando se procura algo.
```python
numero = 1
while True:
    if numero * numero > 50:
        break
    numero += 1
print(numero)
```
```saida
8
```
`while True` repetiria para sempre, mas o `break` garante a saída.

## for ou while?
| Situação | Use |
|---|---|
| Passar por cada item de uma lista | `for` |
| Repetir um número conhecido de vezes | `for` com `range` |
| Repetir até algo acontecer | `while` |

## Erros comuns
- Inverter a condição. O `while` diz quando **continuar**, não quando parar. Para "parar ao chegar em 800", escreva "continue enquanto for menor que 800".
- Esquecer de atualizar a variável dentro do laço.

## Resumo
- `while condição:` repete enquanto a condição for verdadeira.
- Algo dentro do laço precisa mudar a condição.
- Um contador responde "quantas voltas foram?".
=== EXEMPLO ===
**O problema:** uma caixa d'água tem 1000 litros e um vazamento. A cada hora, ela perde **10% da água que ainda resta**. Em quantas horas ficará com menos de 500 litros? O encanador quer saber quanto tempo tem.

## Como pensar
1. Não sei quantas horas serão. É justamente a pergunta, então uso `while`.
2. Preparo duas variáveis: `agua` com 1000 e `horas` com 0.
3. Continuo **enquanto** a água for 500 ou mais.
4. A cada volta passa uma hora e a água cai 10%, ou seja, fica com 90%: `agua * 0.9`.

## O código
```python
def horas_ate(agua, minimo):
    horas = 0
    while agua >= minimo:
        agua = agua * 0.9
        horas += 1
    return horas

print(horas_ate(1000, 500))
```
```saida
7
```
Se a água já estiver abaixo do mínimo, o laço nem começa e a resposta é 0. Isso está certo.
=== EXERCICIO ===
Júlia quer comprar um notebook para começar a programar. Ela vai guardar um valor fixo por mês em uma conta que rende **1% ao mês**, e quer saber em quantos meses consegue comprar.

Todo mês acontece o seguinte, nesta ordem:

1. Júlia deposita o valor.
2. O saldo inteiro rende 1%, ou seja, é multiplicado por `1.01`.

## O que fazer
Complete `meses_para_meta(meta, deposito)`, que devolve quantos meses são necessários para o saldo **chegar à meta ou passar dela**. O saldo começa em 0. Use `while`.
```texto
meses_para_meta(1000, 100)  → 10
meses_para_meta(500, 100)   → 5
meses_para_meta(0, 100)     → 0
```
