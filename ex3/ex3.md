# Exercício 3 — Servidor TCP que não faz fila

Dessa vez é TCP na porta 55002. O `servidor_tcp.py` aceita conexões e entrega cada uma a uma thread própria, enquanto o `cliente_tcp.py` recebe um número por argumento, manda uma mensagem e espera a confirmação. Coloquei uma pausa de dois segundos no servidor de propósito: assim fica fácil perceber se os clientes estão sendo atendidos juntos ou um por um.

## Como executei

```bash
python servidor_tcp.py

# Em outro terminal:
1..5 | ForEach-Object { Start-Process python -ArgumentList "cliente_tcp.py", $_ }
```

## Clientes

```text
Cliente 1 conectado ao servidor
Cliente 1 recebeu: Servidor recebeu: Cliente 1
Cliente 2 conectado ao servidor
Cliente 2 recebeu: Servidor recebeu: Cliente 2
Cliente 3 conectado ao servidor
Cliente 3 recebeu: Servidor recebeu: Cliente 3
Cliente 4 conectado ao servidor
Cliente 4 recebeu: Servidor recebeu: Cliente 4
Cliente 5 conectado ao servidor
Cliente 5 recebeu: Servidor recebeu: Cliente 5
```

## Servidor

```text
Servidor TCP aguardando conexões na porta 55002
Conectei com ('127.0.0.1', 58873)
Conexão encerrada: ('127.0.0.1', 58873)
Conectei com ('127.0.0.1', 58874)
Mensagem recebida: Cliente 1
Conectei com ('127.0.0.1', 58875)
Mensagem recebida: Cliente 2
Conectei com ('127.0.0.1', 58876)
Mensagem recebida: Cliente 3
Conectei com ('127.0.0.1', 58877)
Mensagem recebida: Cliente 4
Conectei com ('127.0.0.1', 58878)
Mensagem recebida: Cliente 5
Conexão encerrada: ('127.0.0.1', 58874)
Conexão encerrada: ('127.0.0.1', 58875)
Conexão encerrada: ('127.0.0.1', 58876)
Conexão encerrada: ('127.0.0.1', 58877)
Conexão encerrada: ('127.0.0.1', 58878)
Conectei com ('127.0.0.1', 58879)
Conexão encerrada: ('127.0.0.1', 58879)
```

As duas conexões sem mensagem apareceram por causa da verificação de porta que fiz antes de rodar os clientes: o socket conecta e fecha na hora. Isso não atrapalhou os cinco clientes reais.

## Por que a thread importa

Enquanto quatro threads dormiam na pausa artificial, a thread principal continuava aceitando os outros clientes. Sequencialmente seriam cinco esperas de dois segundos, cerca de dez segundos no total; com threads, o grupo inteiro termina no tempo de uma espera. O preço é ter uma thread por conexão, o que pode ficar caro se o número de clientes crescer muito. Outro detalhe: o código lê uma vez com `recv()`. Funciona para esta mensagem curta, mas em TCP não existe garantia de que uma mensagem de aplicação caiba inteira em uma única leitura — para algo maior, seria preciso um protocolo com tamanho ou delimitador.
