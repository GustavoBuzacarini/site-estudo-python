Quando um programa termina, todas as variáveis somem. Se um jogo não salvasse o progresso em algum lugar, você recomeçaria do zero sempre. A forma mais simples de guardar dados é em um **arquivo**.

## Abrindo um arquivo
```python
with open("recado.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Comprar café")

with open("recado.txt", encoding="utf-8") as arquivo:
    print(arquivo.read())
```
```saida
Comprar café
```
Por partes:

- `open` abre o arquivo. O primeiro valor é o caminho.
- `"w"` é o **modo**: escrever. Sem informar o modo, ele abre para ler.
- `encoding="utf-8"` garante que os acentos funcionem em qualquer computador.
- `as arquivo` dá um nome ao arquivo aberto.
- `with` **fecha o arquivo sozinho** ao terminar o bloco, mesmo se der erro no meio.

| Modo | O que faz |
|---|---|
| `"r"` | lê (é o padrão) |
| `"w"` | escreve e **apaga o que havia antes** |
| `"a"` | acrescenta no final |

## O problema de salvar listas e dicionários
`write` só aceita texto. Para guardar uma lista ou um dicionário, precisamos de um formato que transforme dados em texto e depois faça o caminho de volta. O mais usado é o **JSON**. Ele também é o formato com que sites e APIs conversam, inclusive as APIs de IA.
```python
import json

config = {"tema": "escuro", "volume": 7}
with open("config.json", "w", encoding="utf-8") as arquivo:
    json.dump(config, arquivo)

with open("config.json", encoding="utf-8") as arquivo:
    lido = json.load(arquivo)
print(lido["volume"])
```
```saida
7
```
- `import json` traz a ferramenta, que já vem com o Python.
- `json.dump(dados, arquivo)` **grava**.
- `json.load(arquivo)` **lê** e devolve a lista ou o dicionário pronto para usar.

> Existem também `dumps` e `loads`, com `s` de *string*. Eles trabalham com texto em vez de arquivo.

## O que pode dar errado
Na primeira vez que o programa roda, o arquivo ainda não existe. Tentar ler causa `FileNotFoundError`. E se alguém mexer no arquivo e estragar o conteúdo, a leitura causa `json.JSONDecodeError`.

Você já conhece a solução: `try` e `except`.
```python
import json

def ler_config():
    try:
        with open("inexistente.json", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return {"tema": "claro"}

print(ler_config())
```
```saida
{'tema': 'claro'}
```
Devolver um valor inicial faz o programa funcionar já no primeiro uso.

Para tratar dois erros da mesma forma, coloque os dois entre parênteses:
```erro
except (FileNotFoundError, json.JSONDecodeError):
```
## Erros comuns
- Abrir com `"w"` um arquivo que você só queria ler. O conteúdo é apagado na hora.
- Trocar a ordem em `json.dump`. Primeiro os dados, depois o arquivo.
- Esquecer o `encoding` e ver os acentos virarem símbolos estranhos no Windows.

## Resumo
- `with open(caminho, modo, encoding="utf-8") as f:` abre e fecha com segurança.
- `json.dump` grava e `json.load` lê.
- Trate o caso de o arquivo ainda não existir.
=== EXEMPLO ===
**O problema:** um joguinho precisa lembrar o recorde entre uma partida e outra. Na primeira partida ainda não há recorde, e isso não pode quebrar o jogo.

## Como pensar
1. São duas ações: gravar e ler. Duas funções.
2. Gravo um dicionário `{"recorde": pontos}` em JSON. Se um dia quiser guardar o nome do jogador, basta acrescentar uma chave.
3. Se o arquivo não existir, o recorde é 0.

## O código
```python
import json

def gravar_recorde(caminho, pontos):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump({"recorde": pontos}, arquivo)

def ler_recorde(caminho):
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            return json.load(arquivo)["recorde"]
    except FileNotFoundError:
        return 0

print(ler_recorde("jogo.json"))
gravar_recorde("jogo.json", 950)
print(ler_recorde("jogo.json"))
```
```saida
0
950
```
=== EXERCICIO ===
Você criou um aplicativo de lista de tarefas e seus amigos adoraram, até fecharem o programa e **perderem tudo**. Um deles ainda abriu o arquivo no Bloco de Notas, apagou um pedaço sem querer, e o aplicativo não abriu mais.

## O que fazer
Complete as duas funções:

- `salvar_tarefas(caminho, tarefas)`: grava a lista de tarefas em JSON.
- `carregar_tarefas(caminho)`: lê e devolve a lista. Se o arquivo **não existir** ou estiver **estragado**, devolve uma lista vazia `[]`.

```texto
salvar_tarefas("t.json", ["estudar", "treinar"])
carregar_tarefas("t.json")       → ["estudar", "treinar"]
carregar_tarefas("nada.json")    → []
```
Use `with` para abrir os arquivos.
