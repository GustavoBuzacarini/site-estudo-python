Você abre um código de seis meses atrás e encontra `def processar(dados)`. O que é `dados`? Uma lista? Um texto? E o que a função devolve? Você precisa ler tudo para descobrir. As **anotações de tipo**, ou *type hints*, respondem a isso na primeira linha.

## Anotando uma função
```python
def repetir(texto: str, vezes: int) -> str:
    return texto * vezes

print(repetir("ha", 3))
```
```saida
hahaha
```
- `texto: str` diz que `texto` deve ser um texto.
- `vezes: int` diz que `vezes` deve ser um número inteiro.
- `-> str` diz que a função **devolve** um texto.

Quem lê já sabe como usar, sem olhar o conteúdo.

## O Python não obriga
As anotações **não mudam a execução**. Se alguém passar o tipo errado, o Python não reclama por causa da anotação. Então para que servem?

- **O editor ajuda você.** O VS Code completa os métodos certos e avisa sobre erros antes de rodar.
- **Ferramentas conferem.** Programas como o `mypy` leem o projeto todo e apontam tipos incompatíveis.
- **Bibliotecas usam.** O FastAPI e o Pydantic, que você verá no nível difícil, leem as anotações para validar dados de verdade.

## Os tipos mais usados
| Anotação | Significado |
|---|---|
| `int`, `float`, `str`, `bool` | os tipos básicos |
| `list[str]` | lista de textos |
| `dict[str, int]` | dicionário com chave texto e valor inteiro |
| `tuple[int, int]` | tupla com dois inteiros |
| `None` | nada (função que não devolve valor) |

Os colchetes dizem o que existe **dentro** da coleção.
```python
def contar_letras(palavras: list[str]) -> dict[str, int]:
    return {p: len(p) for p in palavras}

print(contar_letras(["sol", "lua"]))
```
```saida
{'sol': 3, 'lua': 3}
```
## Com valor padrão
O tipo vem primeiro e o valor padrão depois.
```python
def saudar(nome: str, educado: bool = True) -> str:
    if educado:
        return f"Bom dia, {nome}."
    return f"E aí, {nome}!"

print(saudar("Ana"))
```
```saida
Bom dia, Ana.
```
## Quando pode não haver valor
A barra vertical significa "ou". `str | None` é "um texto ou nada". É um aviso valioso: quem usar a função sabe que precisa tratar o caso vazio.
```python
def primeiro(nomes: list[str]) -> str | None:
    if not nomes:
        return None
    return nomes[0]

print(primeiro([]))
```
```saida
None
```
## Erros comuns
- Escrever `-> float` depois dos dois-pontos. O certo é antes: `def f() -> float:`.
- Usar `=` no lugar de `:`. `preco = float` cria um valor padrão, não uma anotação.
- Achar que a anotação converte valores. `idade: int` não transforma `"20"` em número.

> Nas empresas, código novo em Python costuma ser tipado. Usar anotações nos seus projetos do GitHub causa boa impressão.

## Resumo
- `parametro: tipo` anota a entrada e `-> tipo` anota a saída.
- `list[float]` diz o que há dentro da lista.
- Não muda a execução, mas documenta e evita erros.
=== EXEMPLO ===
**O problema:** uma equipe tem uma função que calcula o tempo médio de entrega. Um colega passou um dicionário, outro passou textos, e o erro só apareceu com os clientes usando.

## Como pensar
1. O que entra? Uma lista de minutos, que são números inteiros: `list[int]`.
2. O que sai? Uma média, que pode ter casas decimais: `float`.
3. E se a lista estiver vazia? Não existe média. Devolvo `None` e aviso isso na anotação: `float | None`.

## O código
```python
def tempo_medio(entregas: list[int]) -> float | None:
    if not entregas:
        return None
    return sum(entregas) / len(entregas)

print(tempo_medio([30, 45, 60]))
print(tempo_medio([]))
```
```saida
45.0
None
```
Agora o editor avisa o colega assim que ele tentar passar um texto.
=== EXERCICIO ===
Uma startup usa uma IA paga para responder clientes, e cada pergunta custa alguns centavos. No mês passado, um erro fez milhares de chamadas e a conta veio altíssima. A chefe quer uma trava: antes de cada nova chamada, o sistema confere se os gastos do dia ainda cabem no orçamento.

Várias pessoas vão usar essa função, então ela precisa ser clara para quem lê.

## O que fazer
Crie `dentro_do_orcamento(custos, limite=10.0)`, **com anotações** nos dois parâmetros e no retorno:

- `custos` é uma lista de números decimais.
- `limite` é um número decimal, com valor padrão `10.0`.
- Devolve `True` se a soma dos custos for **menor ou igual** ao limite, e `False` se passar.

```texto
dentro_do_orcamento([2.5, 3.0])        → True
dentro_do_orcamento([6.0, 5.0])        → False
dentro_do_orcamento([6.0, 5.0], 20.0)  → True
```
