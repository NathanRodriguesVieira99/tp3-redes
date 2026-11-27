import socket
import threading
import time

def atender(conexao, endereco):
    print(f"Conectei com {endereco}")

    try:
        conteudo = conexao.recv(1024)

        if conteudo:
            mensagem = conteudo.decode()
            print(f"Mensagem recebida: {mensagem}")

            time.sleep(2)

            conexao.sendall(f"Servidor recebeu: {mensagem}".encode())

    finally:
        conexao.close()
        print(f"Conexão encerrada: {endereco}")

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("127.0.0.1", 55002))
servidor.listen(5)

print("Servidor TCP aguardando conexões na porta 55002")

try:
    while True:
        conexao, endereco = servidor.accept()

        tarefa = threading.Thread(target=atender, args=(conexao, endereco))
        tarefa.start()

except KeyboardInterrupt:
    print("\nEncerrando o servidor...")

finally:
    servidor.close()
