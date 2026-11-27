# Exercício 2 — Um echo UDP, dos dois lados

Aqui o `servidor_udp.py` fica parado na porta 55001 esperando datagramas. Quando chega um, ele devolve exatamente o mesmo conteúdo para quem enviou. O `cliente_udp.py` manda dez mensagens, cada uma com um ID e um tamanho maior que o anterior, e espera até dois segundos pelo retorno de cada uma.

## Como executei

```bash
# Terminal 1
python servidor_udp.py

# Terminal 2
python cliente_udp.py
```

## Servidor

```text
Servidor UDP pronto, aguardando mensagens na porta 55001
Recebi de 127.0.0.1:50700 -> 106 bytes
Recebi de 127.0.0.1:50700 -> 206 bytes
Recebi de 127.0.0.1:50700 -> 306 bytes
Recebi de 127.0.0.1:50700 -> 406 bytes
Recebi de 127.0.0.1:50700 -> 506 bytes
Recebi de 127.0.0.1:50700 -> 606 bytes
Recebi de 127.0.0.1:50700 -> 706 bytes
Recebi de 127.0.0.1:50700 -> 806 bytes
Recebi de 127.0.0.1:50700 -> 906 bytes
Recebi de 127.0.0.1:50700 -> 1006 bytes
```

## Cliente

```text
Enviei o ID 01 com 106 bytes
Recebi o ID 01 com 106 bytes
Enviei o ID 02 com 206 bytes
Recebi o ID 02 com 206 bytes
Enviei o ID 03 com 306 bytes
Recebi o ID 03 com 306 bytes
Enviei o ID 04 com 406 bytes
Recebi o ID 04 com 406 bytes
Enviei o ID 05 com 506 bytes
Recebi o ID 05 com 506 bytes
Enviei o ID 06 com 606 bytes
Recebi o ID 06 com 606 bytes
Enviei o ID 07 com 706 bytes
Recebi o ID 07 com 706 bytes
Enviei o ID 08 com 806 bytes
Recebi o ID 08 com 806 bytes
Enviei o ID 09 com 906 bytes
Recebi o ID 09 com 906 bytes
Enviei o ID 10 com 1006 bytes
Recebi o ID 10 com 1006 bytes

IDs enviados: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
IDs recebidos: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
Total recebido: 10
```

## Leitura dos resultados

Os dez pacotes voltaram, de 106 a 1006 bytes, e na ordem esperada. Como o teste foi local e o cliente esperava uma resposta antes de mandar a próxima mensagem, não houve congestionamento nem perda. Isso não é uma garantia do UDP: ele não promete entrega, ordem nem tamanho de buffer suficiente. Os IDs e o timeout que coloquei no cliente são justamente o que a aplicação precisa acrescentar quando quer um mínimo de confiabilidade sem transformar UDP em TCP.
