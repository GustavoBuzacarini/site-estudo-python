"""Roda o código do aluno em um processo separado e grava o resultado em JSON.

Uso: executor.py <entrada.json> <saida.json>
"""
import contextlib
import io
import json
import sys
import traceback


def descrever(erro):
    texto = str(erro)
    if isinstance(erro, AssertionError):
        return texto or "o resultado foi diferente do esperado"
    return f"{type(erro).__name__}: {texto}"


def main():
    with open(sys.argv[1], encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
    saida = io.StringIO()
    resultado = {"erro": None, "linha": None, "testes": [], "saida": ""}
    espaco = {"__name__": "aluno"}
    with contextlib.redirect_stdout(saida):
        try:
            exec(compile(dados["codigo"], "seu_codigo.py", "exec"), espaco)
        except BaseException as erro:  # inclui sys.exit() do aluno
            linhas = [q.lineno for q in traceback.extract_tb(erro.__traceback__)
                      if q.filename == "seu_codigo.py"]
            resultado["erro"] = descrever(erro)
            resultado["linha"] = linhas[-1] if linhas else None
    resultado["saida"] = saida.getvalue()[:4000]
    for nome, teste in dados["testes"]:
        item = {"nome": nome, "ok": False, "detalhe": "", "imprimiu": False}
        if resultado["erro"] is None:
            escrito = io.StringIO()
            ambiente = dict(espaco)
            ambiente["SAIDA"] = saida.getvalue()
            try:
                with contextlib.redirect_stdout(escrito):
                    exec(teste, ambiente)
                item["ok"] = True
            except BaseException as erro:
                item["detalhe"] = descrever(erro)[:300]
                item["imprimiu"] = bool(escrito.getvalue())
        resultado["testes"].append(item)
    with open(sys.argv[2], "w", encoding="utf-8") as arquivo:
        json.dump(resultado, arquivo)


if __name__ == "__main__":
    main()
