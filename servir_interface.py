"""
Servidor estático da Interface Web — Sistema Acadêmico Distribuído.

Não faz parte da regra de negócio: é apenas um servidor HTTP simples (stdlib,
sem dependências extras) que entrega a página `interface.html` em
http://localhost:8080. A interface, no navegador, consome os três
microsserviços (Alunos :8001, Disciplinas :8002, Matrículas :8003) via HTTP.

Usa um servidor com threads (ThreadingHTTPServer) para que conexões ociosas de
"preconnect" abertas pelo navegador não travem o atendimento das requisições.

Executar:
    python servir_interface.py
"""
import os
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

PORTA = 8080
RAIZ = os.path.dirname(os.path.abspath(__file__))


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=RAIZ, **kwargs)

    def do_GET(self):
        # A raiz "/" serve diretamente a interface.
        if self.path in ("/", ""):
            self.path = "/interface.html"
        return super().do_GET()

    def log_message(self, *args):
        pass  # silencia o log de cada requisição


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORTA), Handler)
    server.daemon_threads = True
    url = f"http://localhost:{PORTA}"
    print(f"Interface Web no ar em {url}", flush=True)
    print("Pressione Ctrl+C para encerrar.", flush=True)
    # Abre o navegador em segundo plano para nao bloquear o servidor.
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nEncerrando a interface.")
    finally:
        server.shutdown()


if __name__ == "__main__":
    main()
