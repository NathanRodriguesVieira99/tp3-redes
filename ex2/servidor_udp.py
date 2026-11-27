import socket

escuta = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
escuta.bind(("127.0.0.1", 55001))

print("Servidor UDP pronto, aguardando mensagens na porta 55001")

try:
    while True:
        payload, remetente = escuta.recvfrom(65535)
        ip, porta_cliente = remetente

        print(f"Recebi de {ip}:{porta_cliente} -> {len(payload)} bytes")

        escuta.sendto(payload, remetente)

except KeyboardInterrupt:
    print("\nEncerrando o servidor...")

finally:
    escuta.close()
