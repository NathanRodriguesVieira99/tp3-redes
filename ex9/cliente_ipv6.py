import socket

PORTA = 55006
TENTATIVAS = (
    (socket.AF_INET6, "::1"),
    (socket.AF_INET, "127.0.0.1"),
)

for familia, host in TENTATIVAS:
    try:
        with socket.socket(familia, socket.SOCK_STREAM) as cliente:
            cliente.settimeout(3)

            print(f"Tentando {familia.name} em {host}...")

            cliente.connect((host, PORTA))

            print("Conectei!")
            print("Família usada:", familia.name)
            print("Endereço local:", cliente.getsockname())
            print("Endereço remoto:", cliente.getpeername())

            cliente.sendall(b"Teste de comunicacao TP3")

            resposta = cliente.recv(1024)
            print("Resposta:", resposta.decode())

            break

    except OSError as erro:
        print("Falha:", erro)
        print("Vou tentar a próxima família...")

else:
    print("Nenhuma conexão foi estabelecida")
