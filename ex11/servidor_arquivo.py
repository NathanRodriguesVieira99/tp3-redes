import socket
import struct

def ler_exatamente(conexao, quantidade):
    bloco = b""

    while len(bloco) < quantidade:
        pedaco = conexao.recv(quantidade - len(bloco))

        if not pedaco:
            raise ConnectionError("A conexão caiu antes do esperado")

        bloco += pedaco

    return bloco

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("127.0.0.1", 55007))
servidor.listen(5)

print("Servidor de arquivos ouvindo na porta 55007")

try:
    conexao, endereco = servidor.accept()

    with conexao:
        conexao.settimeout(10)
        print("Cliente conectado:", endereco)

        cabecalho = ler_exatamente(conexao, 8)
        esperado = struct.unpack("!Q", cabecalho)[0]
        print("O cliente vai enviar", esperado, "bytes")

        recebidos = 0
        blocos = 0

        with open("arquivo_recebido.bin", "wb") as destino:
            while recebidos < esperado:
                pedaco = conexao.recv(min(4096, esperado - recebidos))

                if not pedaco:
                    raise ConnectionError("A transferência ficou incompleta")

                destino.write(pedaco)
                recebidos += len(pedaco)
                blocos += 1

        print(f"Recebi {recebidos} bytes em {blocos} blocos")
        print("Arquivo salvo como arquivo_recebido.bin")

        conexao.sendall(b"OK")
        print("Transferência concluída!")

finally:
    servidor.close()
