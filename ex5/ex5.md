# Exercício 5 — HTTP/1.1 na mão, sem framework

O `ex5.py` abre um socket TCP em 127.0.0.1:55003 e entende o mínimo necessário para responder uma requisição: lê até encontrar a linha em branco que termina os cabeçalhos, olha o método e o caminho e devolve o status correspondente. Nada de Flask, nada de biblioteca HTTP.

## Testes feitos

```bash
curl -i http://127.0.0.1:55003/
curl -i http://127.0.0.1:55003/health
curl -i http://127.0.0.1:55003/inexistente
```

## Respostas

```text
HTTP/1.1 200 OK
Content-Type: text/plain; charset=utf-8
Content-Length: 33
Connection: close

Servidor HTTP do TP3 funcionando!
```

```text
HTTP/1.1 200 OK
Content-Type: text/plain; charset=utf-8
Content-Length: 2
Connection: close

OK
```

```text
HTTP/1.1 404 Not Found
Content-Type: text/plain; charset=utf-8
Content-Length: 23
Connection: close

Página não encontrada
```

## Log do servidor

```text
Servidor HTTP no ar: http://127.0.0.1:55003
Pedido de ('127.0.0.1', 58884): GET / HTTP/1.1
Respondi com 200 OK
Pedido de ('127.0.0.1', 58885): GET /health HTTP/1.1
Respondi com 200 OK
Pedido de ('127.0.0.1', 58886): GET /inexistente HTTP/1.1
Respondi com 404 Not Found
```

## Por que esses cabeçalhos

`Content-Length` é contado depois de transformar o texto em UTF-8, porque é isso que viaja pelo fio: bytes, não caracteres. Com `Connection: close` o cliente sabe que a conexão acaba depois daquela resposta — e ela acaba mesmo quando saímos do bloco `with conexao`. `/` e `/health` responderam 200, um caminho qualquer respondeu 404. É um servidor sequencial, bom para estudar o protocolo e ruim para produção.
