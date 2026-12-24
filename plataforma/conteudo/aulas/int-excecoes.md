Seu programa funciona perfeitamente até alguém digitar "dez" no lugar de 10. Arquivos somem, a internet cai, pessoas erram. Um bom programa não é o que nunca encontra problemas, e sim o que sabe o que fazer quando eles aparecem.

## O que é uma exceção
Quando o Python não consegue executar uma instrução, ele **levanta uma exceção** e para o programa ali mesmo.
```erro
int("dez")
# ValueError: invalid literal for int() with base 10: 'dez'
```
A mensagem tem duas partes: o **tipo** do erro (`ValueError`) e a explicação.

| Tipo | Quando acontece |
|---|---|
| `ValueError` | valor com formato inválido, como `int("dez")` |
| `TypeError` | tipos misturados, como `"a" + 1` |
| `ZeroDivisionError` | divisão por zero |
| `KeyError` | chave que não existe no dicionário |
| `IndexError` | posição que não existe na lista |
| `FileNotFoundError` | arquivo não encontrado |

## try e except
`try` significa "tente". `except` diz o que fazer se der errado.
```python
def ler_idade(texto):
    try:
        return int(texto)
    except ValueError:
        return None

print(ler_idade("30"))
print(ler_idade("trinta"))
```
```saida
30
None
```
- Se tudo der certo no `try`, o `except` é ignorado.
- Se algo der errado, o Python **abandona o try na linha do erro** e pula para o `except`.
- Depois disso, o programa continua normalmente.

## Diga qual erro você espera
Um `except` sem tipo captura tudo, até um nome digitado errado por você. O erro fica escondido e você perde horas procurando.
```erro
try:
    total = preco * quantidde   # nome digitado errado
except:                         # esconde o seu próprio erro
    total = 0
```
Informe sempre o tipo: `except ValueError:`. Para mais de um, use parênteses: `except (ValueError, TypeError):`.

## Coloque pouca coisa no try
Deixe no `try` só a linha que pode falhar. Fica claro o que você está protegendo.

## Um item com erro não derruba os outros
Quando o `try` fica **dentro** do `for`, só aquele item é pulado, e o laço segue.
```python
lidos = []
for texto in ["10", "x", "30"]:
    try:
        lidos.append(int(texto))
    except ValueError:
        print("Ignorado:", texto)
print(lidos)
```
```saida
Ignorado: x
[10, 30]
```
Se o `try` ficasse por fora do `for`, o "x" encerraria o laço e o 30 nunca seria lido.

## Avisando que algo está errado: raise
Você também pode levantar um erro, para impedir que um valor inválido siga adiante.
```python
def sacar(saldo, valor):
    if valor > saldo:
        raise ValueError("saldo insuficiente")
    return saldo - valor

try:
    sacar(50, 80)
except ValueError as erro:
    print("Não deu:", erro)
```
```saida
Não deu: saldo insuficiente
```
`as erro` guarda a exceção para você poder mostrar a mensagem.

## Resumo
- `try` tenta, e `except Tipo` trata.
- Informe o tipo do erro que você espera.
- Para pular só o item com problema, coloque o `try` dentro do laço.
=== EXEMPLO ===
**O problema:** um termômetro envia medidas como texto pela rede. Às vezes a conexão falha e chega "erro" no lugar do número. O painel precisa mostrar a maior temperatura válida, sem travar.

## Como pensar
1. Preciso transformar cada texto em número: `float(texto)`.
2. Isso pode falhar com `ValueError`, então vai dentro do `try`.
3. Uma medida ruim não pode estragar as outras, então o `try` fica dentro do `for`.
4. Se nenhuma medida for válida, `max` de uma lista vazia daria erro. Nesse caso devolvo `None`.

## O código
```python
def maior_temperatura(medidas):
    validas = []
    for texto in medidas:
        try:
            validas.append(float(texto))
        except ValueError:
            continue
    if not validas:
        return None
    return max(validas)

print(maior_temperatura(["21.5", "erro", "23.0"]))
```
```saida
23.0
```
`continue` pula para a próxima volta do laço.
=== EXERCICIO ===
O contador de uma pequena empresa recebe os gastos em uma planilha preenchida por várias pessoas. No meio dos números aparecem coisas como "a confirmar" e células vazias. O programa antigo travava na primeira célula errada, e ele tinha de somar tudo à mão.

## O que fazer
Complete `somar_gastos(celulas)`, que recebe uma lista de **textos** e devolve dois valores:

1. A **soma** dos que são números, usando `float`.
2. **Quantas células foram ignoradas** por não serem números.

```texto
somar_gastos(["10", "a confirmar", "5.5", ""])  → (15.5, 2)
```
Saber quantas foram ignoradas é importante: o contador precisa conferir essas células depois. Use `try/except`.
