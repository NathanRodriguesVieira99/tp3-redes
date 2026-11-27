import socket
import sys

identificador = sys.argv[1]

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
    cliente.settimeout(10)
    cliente.connect(("127.0.0.1", 55002))

    print(f"Cliente {identificador} conectado ao servidor")

    cliente.sendall(f"Cliente {identificador}".encode())
    resposta = cliente.recv(1024)

    print(f"Cliente {identificador} recebeu: {resposta.decode()}")
