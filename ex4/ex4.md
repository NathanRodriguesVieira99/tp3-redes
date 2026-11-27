# Exercício 4 — Diagnóstico com connect_ex()

Em vez de deixar uma exceção interromper o programa, usei `connect_ex()` para testar três portas em 127.0.0.1: a 55002 (onde deixei o servidor do exercício 3 rodando), a 55003 (livre) e a 22 (SSH). Cada tentativa tem timeout de dois segundos e o tempo gasto é medido com `time.perf_counter()`.

## Comando

```bash
python ex4.py
```

## Saída

```text
Alvo: 127.0.0.1 | Porta: 55002
Código retornado: 0 (No error)
Tempo da tentativa: 0.655 ms
Resultado: porta aberta
----------------------------------------
Alvo: 127.0.0.1 | Porta: 55003
Código retornado: 10035 (Unknown error)
Tempo da tentativa: 2005.628 ms
Resultado: sem conexão
----------------------------------------
Alvo: 127.0.0.1 | Porta: 22
Código retornado: 10035 (Unknown error)
Tempo da tentativa: 2004.763 ms
Resultado: sem conexão
----------------------------------------
```

Conferência com `netstat -ano | Select-String ':55002'`:

```text
TCP    127.0.0.1:55002        0.0.0.0:0              LISTENING       27064
```

## Como interpretar

O zero confirma que a porta 55002 estava aceitando conexões, e o netstat mostra o servidor em `LISTENING`. As outras duas não responderam dentro do prazo. No Linux esse cenário costuma aparecer como código 111 (`Connection refused`); aqui no Windows o retorno foi 10035 (`WSAEWOULDBLOCK`) e as tentativas duraram os dois segundos completos do timeout. É uma diferença de sistema operacional, não de lógica do script: o importante é que qualquer código diferente de zero significou “não conectei”.

O `connect_ex()` ajuda porque devolve o motivo da falha em vez de exigir um `try/except` só para descobrir o que aconteceu, e o timeout impede que a varredura fique presa para sempre. Ainda assim, este teste só prova que existe algo escutando na porta; ele não diz se o serviço por trás está funcionando certo.
