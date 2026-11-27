import os
import socket
import time

ALVO = "127.0.0.1"
PORTAS = (55002, 55003, 22)

for porta in PORTAS:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sonda:
        sonda.settimeout(2)

        inicio = time.perf_counter()
        codigo = sonda.connect_ex((ALVO, porta))
        duracao = (time.perf_counter() - inicio) * 1000

    print(f"Alvo: {ALVO} | Porta: {porta}")
    print(f"Código retornado: {codigo} ({os.strerror(codigo)})")
    print(f"Tempo da tentativa: {duracao:.3f} ms")
    print("Resultado: porta aberta" if codigo == 0 else "Resultado: sem conexão")
    print("-" * 40)
