# Exercício 9 — IPv6 primeiro, IPv4 como plano B

Os dois programas desta pasta tentam `AF_INET6` em `::1` na porta 55006. Se não der, caem para `AF_INET` em `127.0.0.1`. O servidor escolhe a família ao abrir o socket; o cliente percorre a mesma ordem e para na primeira conexão que der certo.

## Servidor

```text
Servidor ouvindo em ::1:55006 (AF_INET6)
Conexão recebida de: ('::1', 58906, 0, 0)
Mensagem: Teste de comunicacao TP3
```

## Cliente

```text
Tentando AF_INET6 em ::1...
Conectei!
Família usada: AF_INET6
Endereço local: ('::1', 58906, 0, 0)
Endereço remoto: ('::1', 55006, 0, 0)
Resposta: Mensagem recebida com sucesso
```

Conferindo com `netstat -ano`:

```text
TCP    [::1]:55006            [::1]:58906            TIME_WAIT       0
```

## Como ler isso

A conexão aconteceu inteira no loopback IPv6 (`::1`), então o teste mostra que a pilha IPv6 desta máquina funciona localmente. Não prova que há IPv6 para a Internet por aqui.

## Teste controlado do fallback

Como na execução normal o IPv6 funcionou de primeira, o plano B não chegou a ser usado. Para evidenciá-lo, subi temporariamente um servidor que escutava só em IPv4 na mesma porta e rodei o `cliente_ipv6.py` sem alterá-lo:

```text
Tentando AF_INET6 em ::1...
Falha: [WinError 10061] Nenhuma conexão pôde ser feita porque a máquina de destino as recusou ativamente
Vou tentar a próxima família...
Tentando AF_INET em 127.0.0.1...
Conectei!
Família usada: AF_INET
Endereço local: ('127.0.0.1', 49349)
Endereço remoto: ('127.0.0.1', 55006)
Resposta: Mensagem recebida com sucesso
```

Do lado do servidor de teste:

```text
Servidor de teste IPv4 ouvindo em 127.0.0.1:55006
Conexão recebida de: ('127.0.0.1', 49349)
Mensagem: Teste de comunicacao TP3
```

Isso mostra a robustez prática da aplicação: a falha da primeira família é tratada como um passo normal do algoritmo, e o cliente continua funcional desde que exista um servidor acessível na família seguinte.
