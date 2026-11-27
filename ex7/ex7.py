import socket
import ssl

HOST = "example.com"
PORTA = 443

contexto = ssl.create_default_context()

with socket.create_connection((HOST, PORTA), timeout=10) as conexao_tcp:
    with contexto.wrap_socket(conexao_tcp, server_hostname=HOST) as tls:
        cert = tls.getpeercert()

        print(f"Conectei em {HOST}:{PORTA}")
        print("IP remoto:", tls.getpeername()[0])

        print("\n=== CERTIFICADO ===")
        print("Emitido para:", cert["subject"])
        print("Emitido por:", cert["issuer"])
        print("Válido desde:", cert["notBefore"])
        print("Válido até:", cert["notAfter"])

        print("\n=== CONEXÃO TLS ===")
        print("Versão:", tls.version())
        print("Cifra:", tls.cipher())

        pem = ssl.DER_cert_to_PEM_cert(tls.getpeercert(binary_form=True))

        with open("certificado.pem", "w") as arquivo:
            arquivo.write(pem)

        print("\nCertificado salvo em certificado.pem")
        print("Handshake concluído com sucesso!")
