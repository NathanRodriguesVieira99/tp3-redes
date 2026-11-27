import socket
import ssl

def resposta_http(conteudo):
    cabecalhos = (
        "HTTP/1.1 200 OK\r\n"
        "Content-Type: text/plain\r\n"
        f"Content-Length: {len(conteudo)}\r\n"
        "Connection: close\r\n"
        "\r\n"
    )

    return cabecalhos.encode() + conteudo

contexto = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
contexto.load_cert_chain(
    certfile="certificado.pem",
    keyfile="chave.pem"
)

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("127.0.0.1", 55005))
servidor.listen(5)

print("Servidor TLS iniciado na porta 55005")

try:
    while True:
        conexao, endereco = servidor.accept()

        with conexao:
            conexao.settimeout(5)

            try:
                with contexto.wrap_socket(
                    conexao, server_side=True
                ) as tls:
                    print(f"Conexão recebida de {endereco}")
                    print("Versão TLS:", tls.version())
                    print("Cifra:", tls.cipher())

                    cabecalho = b""

                    while b"\r\n\r\n" not in cabecalho:
                        bloco = tls.recv(4096)
                        if not bloco:
                            break
                        cabecalho += bloco

                    if not cabecalho:
                        continue

                    linha = cabecalho.decode(errors="replace").split("\r\n")[0]
                    print("Requisição:", linha)

                    tls.sendall(
                        resposta_http(b"Servidor TLS do TP3 funcionando!")
                    )

                    print("Resposta enviada: 200 OK")

            except OSError as erro:
                print("Erro na conexão:", erro)

except KeyboardInterrupt:
    print("\nEncerrando o servidor...")

finally:
    servidor.close()
