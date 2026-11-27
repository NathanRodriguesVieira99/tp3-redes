# Exercício 7 — Cliente TLS olhando o certificado

O `ex7.py` usa `socket` para abrir a conexão e `ssl` para transformá-la em TLS. O contexto padrão confere certificado e nome do servidor; aqui o alvo foi `example.com:443`. Depois do handshake, o programa mostra dados do certificado, a versão do TLS e a cifra negociada, e salva o certificado em PEM.

Um detalhe do ambiente: no Windows, o Python não encontrou a lista de autoridades certificadoras sozinho. Rodei com `SSL_CERT_FILE` apontando para o bundle do `certifi`:

```bash
$env:SSL_CERT_FILE = python -c "import certifi; print(certifi.where())"
python ex7.py
```

## Saída

```text
Conectei em example.com:443
IP remoto: 172.66.147.243

=== CERTIFICADO ===
Emitido para: ((('commonName', 'example.com'),),)
Emitido por: ((('countryName', 'US'),), (('organizationName', 'SSL Corporation'),), (('commonName', 'Cloudflare TLS Issuing ECC CA 3'),))
Válido desde: Nov 24 23:48:34 2026 GMT
Válido até: Feb 22 23:53:08 2027 GMT

=== CONEXÃO TLS ===
Versão: TLSv1.3
Cifra: ('TLS_AES_256_GCM_SHA384', 'TLSv1.3', 256)

Certificado salvo em certificado.pem
Handshake concluído com sucesso!
```

O arquivo gerado começa com `-----BEGIN CERTIFICATE-----`, como esperado para PEM. No Windows:

```text
certificado.pem  1438 bytes
```

Conferindo com OpenSSL:

```text
subject=CN=example.com
issuer=C=US, O=SSL Corporation, CN=Cloudflare TLS Issuing ECC CA 3
notBefore=Nov 24 23:48:34 2026 GMT
notAfter=Feb 22 23:53:08 2027 GMT
```

## O que isso prova

O handshake passou com a verificação ligada, então o cliente aceitou a identidade apresentada de acordo com as autoridades que confia e negociou TLS 1.3 com AES-256-GCM. TLS dá confidencialidade, integridade e autenticação do servidor — exatamente o que evita interceptação e alteração no meio do caminho em sistemas distribuídos. Aqui foi testado o handshake, não uma requisição HTTP sobre TLS.
