Você muda uma linha em uma função que funcionava. Será que quebrou algo? Conferir tudo à mão, toda vez, é impossível em um projeto grande. **Testes automáticos** conferem por você em segundos, e é por isso que quase toda vaga de programação pede esse conhecimento.

## assert: a afirmação
`assert` significa "afirmo que". Se a afirmação for verdadeira, nada acontece. Se for falsa, o Python levanta um `AssertionError`.
```python
assert 2 + 2 == 4
print("Passou")
```
```saida
Passou
```
```erro
assert 2 + 2 == 5     # AssertionError
```
## Escrevendo um teste
Um teste é uma função que chama o seu código e afirma qual deve ser a resposta.
```python
def dobro(n):
    return n * 2

def test_dobro():
    assert dobro(4) == 8

test_dobro()
print("Tudo certo")
```
```saida
Tudo certo
```
O nome começa com `test_` porque é assim que o **pytest**, a ferramenta mais usada em Python, encontra os testes. No seu computador, você salvaria em um arquivo `test_algo.py` e rodaria:
```texto
pip install pytest
pytest
```
Ele executa todas as funções `test_` e mostra quais passaram. Aqui na plataforma, você só escreve as funções e nós as executamos.

## O que é um bom teste
Um teste que passa sempre não serve para nada. O bom teste **falha quando o código está errado**. Veja esta função com defeito:
```python
def maior_de_idade(idade):
    return True      # defeito: responde sim para todo mundo

assert maior_de_idade(30) is True
print("O teste passou, mas a função está errada")
```
```saida
O teste passou, mas a função está errada
```
Testar só com 30 não revelou o problema. Um segundo teste, com 10, revelaria.

## Que casos testar
- **O caso de sim:** uma pessoa de 30 anos pode entrar.
- **O caso de não:** uma de 10 não pode.
- **O limite:** e quem tem **exatamente 18**? É onde mora a maioria dos defeitos, porque é fácil trocar `>=` por `>`.
- **Os casos estranhos:** lista vazia, zero, valor negativo.

> Regra prática: para uma condição com limite, teste o valor exato do limite e um logo abaixo dele.

## Um assunto por teste
Prefira vários testes pequenos a um gigante. Quando um falhar, o nome já conta o que quebrou.
```python
def maior_de_idade(idade):
    return idade >= 18

def test_adulto_pode():
    assert maior_de_idade(30) is True

def test_crianca_nao_pode():
    assert maior_de_idade(10) is False

for teste in (test_adulto_pode, test_crianca_nao_pode):
    teste()
print("2 testes passaram")
```
```saida
2 testes passaram
```
## Erros comuns
- Esquecer o prefixo `test_`: o pytest ignora a função.
- Usar `print` no lugar de `assert`. Aí é você quem precisa conferir.
- Testar só o caso em que tudo dá certo.

## Resumo
- `assert condição` falha se a condição for falsa.
- Funções de teste começam com `test_`.
- Teste o sim, o não e o limite.
=== EXEMPLO ===
**O problema:** um aplicativo de senhas exige no mínimo 8 caracteres. Alguém alterou a função e o aplicativo passou a aceitar senhas curtas. Ninguém percebeu por semanas.

## Como pensar
1. A regra: 8 ou mais é válida.
2. Caso de sim: uma senha longa.
3. Caso de não: uma senha bem curta.
4. Limite: exatamente 8 deve passar, e 7 não. Se alguém trocar `>=` por `>`, o teste do 8 avisa.

## O código
```python
def senha_valida(senha):
    return len(senha) >= 8

def test_senha_longa():
    assert senha_valida("abcdefghijkl") is True

def test_senha_curta():
    assert senha_valida("abc") is False

def test_limite():
    assert senha_valida("12345678") is True
    assert senha_valida("1234567") is False

test_senha_longa()
test_senha_curta()
test_limite()
print("3 testes passaram")
```
```saida
3 testes passaram
```
=== EXERCICIO ===
A loja **Tudo Aqui** dá frete grátis em compras **a partir de 200 reais**. No último ajuste, alguém errou a regra e clientes com pedidos de exatamente 200 reais foram cobrados. O time pediu que você escreva testes para isso nunca mais acontecer.

A função `frete_gratis(valor)` já existe e está correta.

## O que fazer
Escreva funções `test_...` que confiram:

- um pedido com valor alto, que tem frete grátis;
- um pedido com valor baixo, que não tem;
- o **limite** de exatamente 200.

Seus testes vão ser executados contra a versão correta e contra **três versões com defeito**. Eles precisam passar na correta e falhar nas outras.

> Você não precisa chamar as funções de teste. A plataforma faz isso.
