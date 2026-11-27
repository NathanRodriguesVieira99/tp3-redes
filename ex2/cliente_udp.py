import socket

DESTINO = ("127.0.0.1", 55001)
BUFFER = 65535

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as cliente:
    cliente.settimeout(2)

    confirmados = []

    for numero in range(1, 11):
        pacote = f"ID={numero:02d}:" + "X" * (numero * 100)
        dados = pacote.encode()

        cliente.sendto(dados, DESTINO)
        print(f"Enviei o ID {numero:02d} com {len(dados)} bytes")

        try:
            eco, _origem = cliente.recvfrom(BUFFER)
            identificador = int(eco.decode().split(":", 1)[0][3:])
            confirmados.append(identificador)

            print(f"Recebi o ID {identificador:02d} com {len(eco)} bytes")

        except socket.timeout:
            print(f"O ID {numero:02d} não voltou a tempo")

print("\nIDs enviados:", list(range(1, 11)))
print("IDs recebidos:", confirmados)
print("Total recebido:", len(confirmados))
