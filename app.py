"""Ponto de entrada: execute `python app.py` para iniciar o site neste computador."""

import os
import threading
import webbrowser

from financeiro import criar_app

app = criar_app()

if __name__ == "__main__":
    host = "127.0.0.1"  # só acessível neste computador (mais seguro)
    porta = int(os.environ.get("PORTA", "8000"))
    endereco = f"http://{host}:{porta}"

    print("=" * 60)
    print(" Controle Financeiro está rodando!")
    print(f" Abra no navegador: {endereco}")
    print(" Para encerrar: volte a esta janela e pressione Ctrl + C")
    print("=" * 60)

    # Abre o navegador sozinho (desative com NAO_ABRIR_NAVEGADOR=1)
    if os.environ.get("NAO_ABRIR_NAVEGADOR") != "1":
        threading.Timer(1.2, webbrowser.open, args=(endereco,)).start()

    app.run(host=host, port=porta, debug=False)
