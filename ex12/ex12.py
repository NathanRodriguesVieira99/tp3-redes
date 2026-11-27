import socket
import threading
import time
from datetime import datetime

def montar_pacote(status, texto):
    corpo = texto.encode("utf-8")

    cabecalhos = (
        f"HTTP/1.1 {status}\r\n"
        "Content-Type: text/plain; charset=utf-8\r\n"
        f"Content-Length: {len(corpo)}\r\n"
        "Connection: close\r\n"
        "\r\n"
    )

    return cabecalhos.encode() + corpo

def processar(conexao, endereco):
    inicio = time.perf_counter()

    with conexao:
        conexao.settimeout(5)

        try:
            dados = b""

            while b"\r\n\r\n" not in dados:
                trecho = conexao.recv(4096)

                if not trecho:
                    break

                dados += trecho

            if not dados:
                return

            linha = dados.decode(errors="replace").split("\r\n")[0]
            partes = linha.split()

            if len(partes) < 3:
                status, texto = "400 Bad Request", "Requisição inválida"
            elif partes[0] != "GET":
                status, texto = "405 Method Not Allowed", "Método não permitido"
            elif partes[1] == "/":
                status, texto = "200 OK", "Servidor final do TP3 funcionando!"
            elif partes[1] == "/health":
                status, texto = "200 OK", "OK"
            else:
                status, texto = "404 Not Found", "Página não encontrada"

            conexao.sendall(montar_pacote(status, texto))

            tempo = (time.perf_counter() - inicio) * 1000
            agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

            print(
                f"[{agora}] {endereco[0]}:{endereco[1]} | "
                f"{linha} | {status} | {tempo:.3f} ms"
            )

        except OSError as erro:
            print(f"Erro nessa conexão: {erro}")

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("127.0.0.1", 55008))
servidor.listen(20)

print("Servidor final do TP3 no ar")
print("Endereço: http://127.0.0.1:55008")
print("Endpoints: / e /health")

try:
    while True:
        conexao, endereco = servidor.accept()

        tarefa = threading.Thread(target=processar, args=(conexao, endereco))
        tarefa.start()

except KeyboardInterrupt:
    print("\nEncerrando o servidor...")

finally:
    servidor.close()
