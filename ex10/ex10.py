import socket
import time

HOST = "127.0.0.1"
INICIO = 55000
FIM = 55009
ABERTAS = []

começo = time.perf_counter()

print("Alvo:", HOST)
print(f"Faixa testada: {INICIO} a {FIM}")
print("Timeout por porta: 0,5 segundo")
print("-" * 40)

for porta in range(INICIO, FIM + 1):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
        cliente.settimeout(0.5)
        codigo = cliente.connect_ex((HOST, porta))

    if codigo == 0:
        ABERTAS.append(porta)
        print(f"Porta {porta}: aberta")
    else:
        print(f"Porta {porta}: fechada (código {codigo})")

total = time.perf_counter() - começo

print("-" * 40)
print("Portas abertas:", ABERTAS)
print("Portas testadas:", FIM - INICIO + 1)
print("Quantidade abertas:", len(ABERTAS))
print(f"Tempo total: {total:.6f} segundos")
