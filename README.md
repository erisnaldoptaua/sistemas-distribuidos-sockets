# sistemas-distribuidos-sockets
Implementação de Sockets TCP e UDP em Python - Conversor de Moedas (UFC-SD)
Disciplina de Sistemas Distribuídos - Prof. Windson Viana (UFC)

## Descrição
Implementação de aplicações Cliente/Servidor em Python utilizando a API de Sockets. O cliente envia um valor em Reais e a moeda desejada, e o servidor calcula a conversão utilizando taxas de câmbio dinâmicas.

## Como Executar

### Teste TCP
1. Iniciar o servidor: `python servidor_tcp.py`
2. Iniciar o cliente: `python cliente_tcp.py`

### Teste UDP
1. Iniciar o servidor: `python servidor_udp.py`
2. Iniciar o cliente: `python cliente_udp.py`

#### Limitações de Teste
1. Numero máximo de conexões simultâneas para teste (5)
2. Endereço ip do servidor (loopback em IPv4 é 127.0.0.1)
