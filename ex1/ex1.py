import socket

COMBINACOES = (
    (socket.AF_INET, socket.SOCK_STREAM),
    (socket.AF_INET, socket.SOCK_DGRAM),
    (socket.AF_INET6, socket.SOCK_STREAM),
    (socket.AF_INET6, socket.SOCK_DGRAM),
)

def inspecionar(familia, tipo):
    with socket.socket(familia, tipo) as sock:
        print(f"Família: {sock.family.name}")
        print(f"Tipo: {sock.type.name}")
        print(f"Timeout padrão: {sock.gettimeout()}")

    print("Socket fechado.")
    print("-" * 35)

for familia, tipo in COMBINACOES:
    inspecionar(familia, tipo)
