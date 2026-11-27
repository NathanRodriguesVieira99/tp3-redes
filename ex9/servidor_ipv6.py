import socket

PORTA = 55006
CANDIDATOS = (
    (socket.AF_INET6, "::1"),
    (socket.AF_INET, "127.0.0.1"),
)

servidor = None

for familia, endereco in CANDIDATOS:
    try:
        servidor = socket.socket(familia, socket.SOCK_STREAM)
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((endereco, PORTA))
        servidor.listen(5)

        print(f"Servidor ouvindo em {endereco}:{PORTA} ({familia.name})")
        break

    except OSError as erro:
        print(f"Não deu com {familia.name}: {erro}")

        if servidor is not None:
            servidor.close()

        servidor = None

if servidor is None:
    raise SystemExit("Não foi possível iniciar o servidor em nenhuma família")

try:
    while True:
        conexao, origem = servidor.accept()

        with conexao:
            print("Conexão recebida de:", origem)

            dados = conexao.recv(1024)
            print("Mensagem:", dados.decode())

            conexao.sendall(b"Mensagem recebida com sucesso")

except KeyboardInterrupt:
    print("\nEncerrando o servidor...")

finally:
    servidor.close()
