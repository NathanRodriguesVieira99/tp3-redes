import socket
import threading
import time

def definir_resposta(metodo, rota):
    if metodo != "GET":
        return "405 Method Not Allowed", "Método não permitido"

    rotas = {
        "/": ("200 OK", "Servidor HTTP do TP3 funcionando!"),
        "/health": ("200 OK", "OK"),
    }

    return rotas.get(rota, ("404 Not Found", "Página não encontrada"))

def responder(conexao, endereco):
    with conexao:
        conexao.settimeout(5)

        try:
            bruto = b""

            while b"\r\n\r\n" not in bruto:
                trecho = conexao.recv(4096)

                if not trecho:
                    break

                bruto += trecho

            if not bruto:
                return

            primeira = bruto.decode(errors="replace").split("\r\n")[0]
            tokens = primeira.split()

            nome_thread = threading.current_thread().name
            print(f"[{nome_thread}] Pedido de {endereco}: {primeira}")

            time.sleep(2)

            if len(tokens) < 3:
                status, corpo = "400 Bad Request", "Requisição inválida"
            else:
                status, corpo = definir_resposta(tokens[0], tokens[1])

            corpo_bytes = corpo.encode("utf-8")
            cabecalhos = (
                f"HTTP/1.1 {status}\r\n"
                "Content-Type: text/plain; charset=utf-8\r\n"
                f"Content-Length: {len(corpo_bytes)}\r\n"
                "Connection: close\r\n"
                "\r\n"
            )

            conexao.sendall(cabecalhos.encode() + corpo_bytes)

            print(f"[{nome_thread}] Respondi com {status}")

        except OSError as erro:
            print(f"Deu problema nessa conexão: {erro}")

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("127.0.0.1", 55004))
servidor.listen(20)

print("Servidor HTTP concorrente na porta 55004")

try:
    while True:
        conexao, endereco = servidor.accept()

        thread = threading.Thread(target=responder, args=(conexao, endereco))
        thread.start()

except KeyboardInterrupt:
    print("\nEncerrando o servidor...")

finally:
    servidor.close()
