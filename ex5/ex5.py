import socket

def escolher_resposta(metodo, caminho):
    if metodo != "GET":
        return "405 Method Not Allowed", "Método não permitido"

    if caminho == "/":
        return "200 OK", "Servidor HTTP do TP3 funcionando!"

    if caminho == "/health":
        return "200 OK", "OK"

    return "404 Not Found", "Página não encontrada"

def montar_resposta(status, corpo):
    corpo_bytes = corpo.encode("utf-8")

    cabecalhos = (
        f"HTTP/1.1 {status}\r\n"
        "Content-Type: text/plain; charset=utf-8\r\n"
        f"Content-Length: {len(corpo_bytes)}\r\n"
        "Connection: close\r\n"
        "\r\n"
    )

    return cabecalhos.encode() + corpo_bytes

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("127.0.0.1", 55003))
servidor.listen(5)

print("Servidor HTTP no ar: http://127.0.0.1:55003")

try:
    while True:
        conexao, endereco = servidor.accept()

        with conexao:
            conexao.settimeout(5)

            try:
                requisicao = b""

                while b"\r\n\r\n" not in requisicao:
                    parte = conexao.recv(4096)
                    if not parte:
                        break
                    requisicao += parte

                if not requisicao:
                    continue

                linha = requisicao.decode(errors="replace").split("\r\n")[0]
                print(f"Pedido de {endereco}: {linha}")

                partes = linha.split()

                if len(partes) < 3:
                    status, corpo = "400 Bad Request", "Requisição inválida"
                else:
                    status, corpo = escolher_resposta(partes[0], partes[1])

                conexao.sendall(montar_resposta(status, corpo))
                print(f"Respondi com {status}")

            except OSError as erro:
                print(f"Deu problema nessa conexão: {erro}")

except KeyboardInterrupt:
    print("\nEncerrando o servidor...")

finally:
    servidor.close()
