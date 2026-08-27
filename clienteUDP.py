import socket

HOST = '127.0.0.1'
PORTA = 7000

# Entradas do console
valor_reais = input("Digite o valor em Reais (ex: 10): ")
moeda_desejada = input("Digite a moeda desejada (dolar, euro, libra): ")

# 1. Cria o socket UDP (SOCK_DGRAM)
cliente_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

mensagem = f"{valor_reais},{moeda_desejada}"

# 2. sendto(): Envia a mensagem SEM precisar fazer connect() prévio.
# O datagrama é disparado diretamente para a tupla (HOST, PORTA).
cliente_udp.sendto(mensagem.encode('utf-8'), (HOST, PORTA))

# 3. recvfrom(): Aguarda o datagrama de resposta vindo do servidor
resposta, _ = cliente_udp.recvfrom(1024)

print(f"\n[Resposta do Servidor UDP]: {resposta.decode('utf-8')}")

# 4. Libera a porta efêmera local do sistema operacional
cliente_udp.close()