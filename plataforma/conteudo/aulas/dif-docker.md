"Na minha máquina funciona." Essa frase virou piada entre programadores, porque acontece o tempo todo: a versão do Python é outra, falta uma biblioteca, o sistema é diferente. O **Docker** empacota o programa **junto com tudo de que ele precisa**, para rodar igual em qualquer lugar.

## A ideia: o contêiner de navio
Antes dos contêineres, cada carga era embarcada de um jeito. Com uma caixa de tamanho padrão, qualquer navio ou caminhão transporta qualquer coisa. No Docker é parecido: dentro da caixa vai a sua aplicação, e qualquer servidor sabe rodar a caixa.

## Três palavras para conhecer
| Palavra | O que é | Comparação |
|---|---|---|
| **Dockerfile** | arquivo de texto com as instruções | a receita |
| **Imagem** | o pacote pronto, criado a partir da receita | o bolo congelado |
| **Contêiner** | a imagem em execução | o bolo servido |

De uma imagem, você pode iniciar vários contêineres.

## As instruções do Dockerfile
O Docker lê de cima para baixo, e cada instrução cria uma **camada**.

- `FROM imagem`: de onde começar. `python:3.13-slim` é um Linux pequeno que já vem com Python.
- `WORKDIR /pasta`: a pasta de trabalho **dentro** da imagem. Cria se não existir.
- `COPY origem destino`: copia arquivos do seu computador para a imagem.
- `RUN comando`: executa **durante a construção**, como instalar bibliotecas.
- `CMD [...]`: o comando que roda **quando o contêiner inicia**. Só um por Dockerfile.

> `RUN` acontece ao montar o pacote. `CMD` acontece ao abrir o pacote.

## Os pontos do COPY
`COPY . .` parece estranho, mas é simples. O primeiro ponto é a pasta do projeto **no seu computador**. O segundo é a pasta atual **dentro da imagem**, definida no `WORKDIR`.

## O truque do cache
O Docker guarda cada camada. Se nada mudou nela, ele reaproveita. Mas, quando uma camada muda, **todas as seguintes são refeitas**.

Instalar bibliotecas demora, e seu código muda toda hora. Por isso copiamos primeiro só o `requirements.txt`, que é a lista de bibliotecas, instalamos, e só depois copiamos o restante. Assim, ao mudar o código, a instalação não se repete.
```texto
COPY requirements.txt .                (muda raramente)
RUN pip install -r requirements.txt    (demora, mas fica guardado)
COPY . .                               (muda sempre)
```
## Construindo e rodando
```texto
docker build -t minha-api .
docker run -p 8000:8000 minha-api
```
- `build` monta a imagem, e `-t` dá um nome a ela.
- `run` inicia o contêiner.
- `-p 8000:8000` liga a porta do seu computador à porta do contêiner. Sem isso, você não consegue acessar.

## O detalhe do 0.0.0.0
Por padrão, o servidor atende só pedidos de dentro do próprio contêiner. Com `--host 0.0.0.0`, ele aceita pedidos de fora. É a causa mais comum de "subiu, mas não abre no navegador".

## Erros comuns
- Copiar tudo antes de instalar, e esperar a instalação a cada mudança.
- Colocar senhas na imagem. Use variáveis de ambiente.
- Esquecer o `.dockerignore` e copiar pastas enormes, como `.venv` e `.git`.

## Resumo
- Dockerfile é a receita, imagem é o pacote e contêiner é o pacote rodando.
- A ordem usual: `FROM`, `WORKDIR`, `COPY` das dependências, `RUN`, `COPY` do resto e `CMD`.
=== EXEMPLO ===
**O problema:** Marcos criou um robô que envia o cardápio do dia para um grupo. No computador dele funciona. No servidor da empresa, a versão do Python é antiga e o robô quebra.

## Como pensar
1. O robô precisa de uma versão certa do Python: `FROM python:3.13-slim`.
2. Defino a pasta de trabalho com `WORKDIR`.
3. Ele usa só um arquivo e **nenhuma biblioteca extra**, então não preciso de `requirements.txt` nem de `RUN`.
4. Ao iniciar, deve rodar `python robo.py`: é o `CMD`. Cada palavra vai entre aspas, em uma lista.

## O Dockerfile
```texto
FROM python:3.13-slim
WORKDIR /robo
COPY robo.py .
CMD ["python", "robo.py"]
```
Agora o servidor não precisa nem ter Python instalado. Basta ter Docker.
=== EXERCICIO ===
A API do restaurante **Sabor de Casa** funciona no seu computador, e a inauguração do aplicativo é na sexta. No servidor, ela não inicia: falta biblioteca e a versão do Python é outra. Você decide empacotar tudo com Docker.

O projeto tem um `requirements.txt` com as bibliotecas e um `main.py` com a variável `app`.

## O que fazer
Escreva o Dockerfile, nesta ordem:

1. Parta de uma imagem do Python.
2. Use `/app` como pasta de trabalho.
3. Copie **somente** o `requirements.txt`.
4. Instale as bibliotecas com `pip install -r`.
5. Copie o restante do projeto.
6. Inicie com o `uvicorn`, aceitando pedidos de fora do contêiner.

> No terminal, o último comando seria `uvicorn main:app --host 0.0.0.0 --port 8000`.

A plataforma confere o que você escreveu, sem executar.
