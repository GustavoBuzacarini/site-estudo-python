Pessoas digitam de qualquer jeito: com espaços sobrando, tudo em maiúsculas, com pontuação errada. Para o computador, `"Ana"`, `"ana"` e `" Ana "` são três textos diferentes. Por isso, uma das tarefas mais comuns de quem programa é **limpar textos**. Em IA também: textos bem tratados geram respostas melhores.

## Métodos de texto
Um método é uma ação que pertence ao valor. Você escreve um ponto e o nome da ação.
```python
nome = "  Maria SILVA "
print(nome.strip())
print(nome.lower())
print(nome.strip().title())
```
```saida
Maria SILVA
  maria silva 
Maria Silva
```
| Método | O que faz |
|---|---|
| `.strip()` | tira os espaços do começo e do fim |
| `.lower()` | deixa tudo minúsculo |
| `.upper()` | deixa tudo maiúsculo |
| `.title()` | deixa a primeira letra de cada palavra maiúscula |
| `.replace(a, b)` | troca `a` por `b` |

Dá para encadear métodos: `nome.strip().title()` primeiro tira os espaços e depois ajusta as letras.

## O texto original não muda
Os métodos **devolvem um texto novo**. Se você não guardar o resultado, ele se perde.
```python
cidade = "natal"
cidade.upper()
print(cidade)
cidade = cidade.upper()
print(cidade)
```
```saida
natal
NATAL
```
## Separar e juntar
`split` corta o texto em uma lista, usando o separador que você escolher. `join` faz o contrário.
```python
linha = "arroz;feijão;ovo"
itens = linha.split(";")
print(itens)
print(", ".join(itens))
```
```saida
['arroz', 'feijão', 'ovo']
arroz, feijão, ovo
```
Se houver dois separadores seguidos, `split` cria um item vazio:
```python
print("a;;b".split(";"))
```
```saida
['a', '', 'b']
```
## Procurando dentro do texto
```python
email = "ana@site.com"
print("@" in email)
print(email.endswith(".com"))
print(email.startswith("bia"))
```
```saida
True
True
False
```
## Texto também tem posições
Assim como nas listas, a contagem começa em 0, e as fatias funcionam do mesmo jeito.
```python
codigo = "BR2026"
print(codigo[0])
print(codigo[:2])
print(len(codigo))
```
```saida
B
BR
6
```
## Limpando uma lista de textos
Junte o que você já sabe: `for` para passar por cada texto, um método para limpar e `append` para guardar.
```python
limpos = []
for texto in [" Sol ", "LUA"]:
    limpos.append(texto.strip().lower())
print(limpos)
```
```saida
['sol', 'lua']
```
## Erros comuns
- Chamar o método e não guardar o resultado.
- Esquecer os parênteses: `nome.lower` não executa nada. O certo é `nome.lower()`.
- Comparar textos sem padronizar. `"SIM" == "sim"` é `False`.

## Resumo
- `strip` tira espaços das pontas e `lower` padroniza as letras.
- `split` separa em lista e `join` junta.
- Guarde sempre o resultado, porque o texto original não muda.
=== EXEMPLO ===
**O problema:** um blog recebe as palavras-chave de cada post em um campo só, separadas por vírgula, e cada autor digita de um jeito: `" Python, IA ,dados,"`. O site precisa de uma lista limpa para montar os filtros.

## Como pensar
1. As palavras vêm grudadas em um texto só: `split(",")` separa.
2. Cada pedaço pode ter espaços e maiúsculas: `strip().lower()`.
3. A vírgula no final cria um pedaço vazio. Só guardo se sobrar algum texto.
4. Vou montando uma lista nova com `append`.

## O código
```python
def limpar_palavras(texto):
    palavras = []
    for pedaco in texto.split(","):
        palavra = pedaco.strip().lower()
        if palavra != "":
            palavras.append(palavra)
    return palavras

print(limpar_palavras(" Python, IA ,dados,"))
```
```saida
['python', 'ia', 'dados']
```
=== EXERCICIO ===
Uma escola vai enviar o link da aula inaugural para os inscritos. Os e-mails chegaram em um único texto, separados por **ponto e vírgula**, e estão uma bagunça: espaços sobrando, letras maiúsculas e até telefones no meio. Na última vez, metade dos envios falhou.

## O que fazer
Complete `limpar_emails(texto)`, que devolve uma **lista** de e-mails:

- sem espaços nas pontas;
- com todas as letras minúsculas;
- apenas com itens que tenham `@`. O restante deve ser descartado.

Mantenha a ordem original.
```texto
limpar_emails(" Ana@Site.com ;bia@site.com; 99999-0000;")
→ ["ana@site.com", "bia@site.com"]
```
