# Exercício 8 — Servidor TLS com certificado local

Primeiro criei um certificado autoassinado para `localhost`, com SAN para `localhost` e `127.0.0.1`. Ele fica em `certificado.pem` e a chave privada em `chave.pem`, dentro desta pasta:

```bash
openssl req -x509 -newkey rsa:2048 -keyout chave.pem -out certificado.pem `
  -days 365 -nodes -subj "/CN=localhost" `
  -addext "subjectAltName=DNS:localhost,IP:127.0.0.1"
```

```text
subject=CN=localhost
issuer=CN=localhost
notBefore=Nov 27 14:59:42 2026 GMT
notAfter=Nov 27 14:59:42 2027 GMT
```

Arquivos criados:

```text
certificado.pem  1170 bytes
chave.pem        1732 bytes
```

O `ex8.py` carrega esse par no `SSLContext`, faz o handshake antes de ler o HTTP e responde 200 para qualquer GET na porta 55005.

## Testes com curl

Sem dizer que confiamos no certificado, o curl recusou:

```text
curl: (60) schannel: SEC_E_UNTRUSTED_ROOT (0x80090325) - A cadeia de certificação foi emitida por uma autoridade que não é de confiança.
```

Com `-k` (ignorando a verificação) e com `--cacert certificado.pem` (confiando explicitamente no certificado local), deu certo:

```text
HTTP/1.1 200 OK
Content-Type: text/plain
Content-Length: 32
Connection: close

Servidor TLS do TP3 funcionando!
```

## Log do servidor

```text
Servidor TLS iniciado na porta 55005
Erro na conexão: [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol
Erro na conexão: [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol
Conexão recebida de ('127.0.0.1', 58904)
Versão TLS: TLSv1.3
Cifra: ('TLS_AES_256_GCM_SHA384', 'TLSv1.3', 256)
Requisição: GET / HTTP/1.1
Resposta enviada: 200 OK
Conexão recebida de ('127.0.0.1', 58905)
Versão TLS: TLSv1.3
Cifra: ('TLS_AES_256_GCM_SHA384', 'TLSv1.3', 256)
Requisição: GET / HTTP/1.1
Resposta enviada: 200 OK
```

Os dois erros de EOF são da primeira tentativa, em que o cliente desistiu depois que o curl rejeitou o certificado.

## Lição

Autoassinado serve para brincar em casa, mas ninguém confia nele por padrão — foi o que o primeiro curl mostrou. `-k` mantém a criptografia, porém abre a porta para um intermediário, porque a identidade deixa de ser verificada. Já `--cacert` diz explicitamente “eu confio neste certificado aqui”. Em produção, o caminho é usar uma CA de verdade e guardar a chave privada com muito cuidado (e, claro, nunca comitá-la).
