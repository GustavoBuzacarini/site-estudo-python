Você tem 30 funções e precisa registrar o horário em que cada uma é chamada. Editar as 30 seria demorado e arriscado. Um **decorador** acrescenta um comportamento a uma função sem mexer no código dela.

## Primeiro: funções também são valores
Uma função pode ser guardada em uma variável e passada para outra função, como um número ou um texto.
```python
def oi():
    return "oi"

apelido = oi
print(apelido())
```
```saida
oi
```
Repare: `oi` **sem parênteses** é a função em si. `oi()` **com parênteses** executa a função.

## Segundo: uma função pode criar outra
```python
def criar_saudacao(palavra):
    def saudar(nome):
        return f"{palavra}, {nome}!"
    return saudar

bom_dia = criar_saudacao("Bom dia")
print(bom_dia("Ana"))
```
```saida
Bom dia, Ana!
```
`criar_saudacao` devolveu a função `saudar`, que continua lembrando o valor de `palavra`.

## Juntando as duas ideias: o decorador
Um decorador **recebe uma função** e **devolve outra** que faz algo a mais. Pense em papel de presente: o presente é o mesmo, mas agora está embrulhado.
```python
def com_aviso(funcao):
    def embrulho():
        print("Começou")
        resultado = funcao()
        print("Terminou")
        return resultado
    return embrulho

@com_aviso
def trabalhar():
    print("Trabalhando...")
    return 42

print(trabalhar())
```
```saida
Começou
Trabalhando...
Terminou
42
```
Passo a passo:

1. `com_aviso` recebe a função original em `funcao`.
2. Dentro dela criamos `embrulho`, que faz algo antes, chama a original e faz algo depois.
3. `return embrulho`, sem parênteses, devolve a nova função.
4. `@com_aviso` acima de `trabalhar` aplica o decorador. É um atalho para `trabalhar = com_aviso(trabalhar)`.

## Funções com parâmetros: `*args` e `**kwargs`
O `embrulho` acima não aceita parâmetros. Para funcionar com qualquer função, ele precisa receber o que vier e repassar.

- `*args` junta os valores comuns, como `5` e `"ana"`.
- `**kwargs` junta os valores com nome, como `taxa=10`.

```python
def mostra_nome(funcao):
    def embrulho(*args, **kwargs):
        print("Chamando", funcao.__name__)
        return funcao(*args, **kwargs)
    return embrulho

@mostra_nome
def somar(a, b):
    return a + b

print(somar(2, b=3))
```
```saida
Chamando somar
5
```
`funcao.__name__` é o nome da função em forma de texto.

## Onde você vai encontrar
No FastAPI, `@app.get("/produtos")` liga uma função a um endereço da internet. Em testes, `@pytest.fixture` prepara dados. Você vai **usar** decoradores muito mais do que criar, mas entender como funcionam tira a mágica.

## Erros comuns
- Escrever `return embrulho()` com parênteses. Isso executa em vez de devolver.
- Esquecer o `return` dentro do embrulho. A função decorada passa a devolver `None`.
- Não repassar `*args, **kwargs`.

## Resumo
- Um decorador recebe uma função e devolve outra.
- `@nome` acima da função aplica o decorador.
- `*args, **kwargs` fazem o embrulho aceitar qualquer parâmetro.
=== EXEMPLO ===
**O problema:** uma loja tem várias funções que calculam preços: algumas devolvem `19.999999`, outras `7.4500001`. Os valores aparecem assim no site. Queremos arredondar o resultado de todas para 2 casas, sem editar uma por uma.

## Como pensar
1. É o mesmo ajuste em várias funções: caso clássico de decorador.
2. O embrulho chama a função original e guarda o resultado.
3. Depois devolve o resultado arredondado com `round`.
4. As funções têm parâmetros diferentes, então uso `*args, **kwargs`.

## O código
```python
def arredondar(funcao):
    def embrulho(*args, **kwargs):
        resultado = funcao(*args, **kwargs)
        return round(resultado, 2)
    return embrulho

@arredondar
def dividir_conta(total, pessoas):
    return total / pessoas

@arredondar
def com_taxa(valor):
    return valor * 1.0349

print(dividir_conta(100, 3))
print(com_taxa(50))
```
```saida
33.33
51.74
```
=== EXERCICIO ===
Um banco digital sofreu uma fraude e descobriu que **ninguém sabia quais operações tinham sido executadas**. A partir de agora, toda função importante precisa deixar rastro. São dezenas de funções, então reescrever cada uma não é opção.

## O que fazer
A lista `historico` já existe. Crie:

- O decorador `registrar`, que a cada chamada **adiciona o nome da função** em `historico` e devolve o resultado original, sem alterar nada.
- A função `transferir(para, valor)`, que devolve o texto `"R$ 50 enviados para Ana"` com os dados recebidos. Aplique `@registrar` nela.

```texto
transferir("Ana", 50)  → "R$ 50 enviados para Ana"
historico              → ["transferir"]
```
O decorador precisa funcionar com qualquer função, com qualquer quantidade de parâmetros.
