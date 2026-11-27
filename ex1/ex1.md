# Exercício 1 — Primeiro contato com o módulo socket

Antes de montar cliente e servidor, resolvi só “abrir a caixa” e ver o que o Python oferece. O `ex1.py` cria quatro sockets sem conectar ninguém: combina IPv4 e IPv6 com TCP (`SOCK_STREAM`) e UDP (`SOCK_DGRAM`). Para cada um ele mostra família, tipo e timeout, e já fecha na sequência.

## Como executei

```bash
python --version
python ex1.py
```

## O que apareceu

```text
Python 3.13.2

Família: AF_INET
Tipo: SOCK_STREAM
Timeout padrão: None
Socket fechado.
-----------------------------------
Família: AF_INET
Tipo: SOCK_DGRAM
Timeout padrão: None
Socket fechado.
-----------------------------------
Família: AF_INET6
Tipo: SOCK_STREAM
Timeout padrão: None
Socket fechado.
-----------------------------------
Família: AF_INET6
Tipo: SOCK_DGRAM
Timeout padrão: None
Socket fechado.
-----------------------------------
```

## O que isso me diz

A família escolhe o tipo de endereço: IPv4 ou IPv6. O tipo escolhe o estilo de conversa. Com `SOCK_STREAM` (TCP) a comunicação é orientada a conexão e os dados chegam como um fluxo contínuo de bytes, então entram `connect()`, `listen()` e `accept()`. Com `SOCK_DGRAM` (UDP) cada mensagem é um datagrama independente, enviado com `sendto()` e lido com `recvfrom()`, sem precisar abrir conexão.

O `None` no timeout quer dizer que as operações ficam bloqueadas até algo acontecer, sem prazo limite. E o fato de os sockets IPv6 terem sido criados só prova que a biblioteca os aceita: não diz nada sobre existir rede IPv6 de verdade por aqui.
