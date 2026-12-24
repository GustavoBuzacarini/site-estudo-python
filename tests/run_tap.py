"""Roda os testes (unittest) e imprime em formato TAP:  py tests/run_tap.py"""
import io
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))


class Tap(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.linhas = []

    def _linha(self, ok, teste):
        nome = (teste._testMethodDoc or teste.id()).strip().splitlines()[0]
        self.linhas.append(f"{'ok' if ok else 'not ok'} {len(self.linhas) + 1} - {nome}")

    def addSuccess(self, teste):
        self._linha(True, teste)

    def addFailure(self, teste, erro):
        super().addFailure(teste, erro)
        self._linha(False, teste)

    def addError(self, teste, erro):
        super().addError(teste, erro)
        self._linha(False, teste)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    resultado = Tap()
    unittest.defaultTestLoader.discover(str(RAIZ / "tests"), top_level_dir=str(RAIZ / "tests")).run(resultado)
    print("TAP version 13")
    print(f"1..{len(resultado.linhas)}")
    print("\n".join(resultado.linhas))
    for teste, texto in resultado.failures + resultado.errors:
        print(f"# {teste.id()}\n# " + texto.replace("\n", "\n# "))
    sys.exit(0 if resultado.wasSuccessful() else 1)
