"""
Inicializador único do Sistema Acadêmico Distribuído.

Sobe, em um só comando, os três microsserviços (Alunos :8001, Disciplinas :8002,
Matrículas :8003) e a interface web (:8080), e abre o navegador. Não depende de
PowerShell nem de política de execução — basta ter o Python instalado.

Executar:
    python iniciar.py
"""
import os
import subprocess
import sys
import threading
import time
import urllib.request
import webbrowser

BASE = os.path.dirname(os.path.abspath(__file__))

# (nome, pasta, porta) de cada microsserviço.
SERVICOS = [
    ("Alunos", "servico_alunos", 8001),
    ("Disciplinas", "servico_disciplinas", 8002),
    ("Matriculas", "servico_matriculas", 8003),
]
PORTA_INTERFACE = 8080

# No Windows, evita abrir uma janela de console nova para cada processo filho.
_FLAGS = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0


def _esperar(porta, tentativas=40):
    """Aguarda uma porta começar a responder em HTTP (health-check)."""
    url = f"http://127.0.0.1:{porta}/"
    for _ in range(tentativas):
        try:
            urllib.request.urlopen(url, timeout=1.5)
            return True
        except Exception:
            time.sleep(0.4)
    return False


def main():
    py = sys.executable  # usa exatamente o mesmo Python que rodou este script
    processos = []

    print("Iniciando o Sistema Academico Distribuido...\n")

    # 1) Sobe os tres microsservicos.
    for nome, pasta, porta in SERVICOS:
        proc = subprocess.Popen(
            [py, "-m", "uvicorn", "main:app", "--port", str(porta)],
            cwd=os.path.join(BASE, pasta),
            creationflags=_FLAGS,
        )
        processos.append(proc)

    # 2) Sobe a interface web (servidor estatico).
    proc_ui = subprocess.Popen(
        [py, "servir_interface.py"],
        cwd=BASE,
        creationflags=_FLAGS,
    )
    processos.append(proc_ui)

    # 3) Aguarda tudo ficar pronto.
    for nome, _pasta, porta in SERVICOS:
        ok = _esperar(porta)
        print(f"  [{'OK' if ok else 'FALHA'}]  {nome:<12} http://localhost:{porta}")
    ui_ok = _esperar(PORTA_INTERFACE)
    print(f"  [{'OK' if ui_ok else 'FALHA'}]  {'Interface':<12} http://localhost:{PORTA_INTERFACE}")

    url = f"http://localhost:{PORTA_INTERFACE}"
    print(f"\nTudo no ar! Abrindo {url}")
    print("Feche esta janela (ou Ctrl+C) para encerrar todos os servicos.\n")
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()

    # 4) Mantem este processo vivo; ao encerrar, derruba todos os filhos.
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nEncerrando os servicos...")
    finally:
        for proc in processos:
            try:
                proc.terminate()
            except Exception:
                pass


if __name__ == "__main__":
    main()
