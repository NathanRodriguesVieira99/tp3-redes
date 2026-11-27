import os
import socket
import struct

NOME = "arquivo_original.bin"
tamanho = os.path.getsize(NOME)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
    cliente.settimeout(10)
    cliente.connect(("127.0.0.1", 55007))

    print("Conectado ao servidor de arquivos")
    print("Arquivo:", NOME)
    print("Tamanho original:", tamanho, "bytes")

    cliente.sendall(struct.pack("!Q", tamanho))

    enviados = 0
    blocos = 0

    with open(NOME, "rb") as origem:
        while True:
            pedaco = origem.read(4096)

            if not pedaco:
                break

            cliente.sendall(pedaco)
            enviados += len(pedaco)
            blocos += 1

    print(f"Enviei {enviados} bytes em {blocos} blocos")

    resposta = cliente.recv(1024)
    print("O servidor respondeu:", resposta.decode())
