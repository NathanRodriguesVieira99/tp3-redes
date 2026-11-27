# Exercício 6 — HTTP concorrente, mesma ideia

Approvei o servidor do exercício 5 e coloquei uma thread para cada conexão em `ex6.py`, agora na porta 55004. Mantive a espera artificial de dois segundos: se o atendimento ainda fosse sequencial, dez chamadas levariam cerca de 20 segundos.

## Como executei

```bash
python ex6.py

# Em outro terminal, dez chamadas em paralelo:
1..10 | ForEach-Object {
    Start-Process curl -ArgumentList '-sS','-i','http://127.0.0.1:55004/health'
}
```

Também fiz um `curl -i http://127.0.0.1:55004/` para conferir a rota principal.

## Resposta da rota principal

```text
HTTP/1.1 200 OK
Content-Type: text/plain; charset=utf-8
Content-Length: 33
Connection: close

Servidor HTTP do TP3 funcionando!
```

As dez chamadas a `/health` voltaram todas com `HTTP/1.1 200 OK`, `Content-Length: 2` e corpo `OK`. Tempo total medido para o grupo: **2,247 segundos**.

## Log do servidor (resumo)

```text
Servidor HTTP concorrente na porta 55004
[Thread-2 (responder)] Pedido de ('127.0.0.1', 58889): GET / HTTP/1.1
[Thread-2 (responder)] Respondi com 200 OK
[Thread-3 (responder)] Pedido de ('127.0.0.1', 58890): GET /health HTTP/1.1
[Thread-4 (responder)] Pedido de ('127.0.0.1', 58891): GET /health HTTP/1.1
[Thread-5 (responder)] Pedido de ('127.0.0.1', 58892): GET /health HTTP/1.1
...
[Thread-12 (responder)] Pedido de ('127.0.0.1', 58899): GET /health HTTP/1.1
[Thread-3 (responder)] Respondi com 200 OK
[Thread-4 (responder)] Respondi com 200 OK
...
[Thread-11 (responder)] Respondi com 200 OK
```

Alguns pedidos aparecem grudados na mesma linha porque as threads escrevem no terminal ao mesmo tempo; isso é só cosmético.

## O que mudou na prática

O loop principal agora só aceita conexões e cria a thread. Quem faz a leitura, decide o status e escreve a resposta é a thread daquele cliente. Assim, uma requisição dormindo nos dois segundos não segura as outras. Continua faltando limite de threads, limite para o tamanho dos cabeçalhos, TLS e suporte completo ao HTTP — por isso continua sendo um exercício, não um servidor de verdade.
