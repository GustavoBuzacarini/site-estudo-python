"""Inicie a plataforma com:  py app.py"""
import sys
import webbrowser
from pathlib import Path

from plataforma.servidor import criar_servidor


def main():
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    try:
        servidor = criar_servidor(porta, Path(__file__).with_name("progresso.json"))
    except OSError:
        sys.exit(f"A porta {porta} está ocupada. Tente: py app.py {porta + 1}")
    endereco = f"http://127.0.0.1:{porta}"
    print(f"Plataforma no ar em {endereco}  (Ctrl+C para parar)")
    if "--sem-navegador" not in sys.argv:
        webbrowser.open(endereco)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nAté a próxima!")


if __name__ == "__main__":
    main()
