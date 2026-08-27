import socket

HOST = '127.0.0.1'
PORTA = 6000

# 1. Coleta de dados via Console (Entrada do usuário)
valor_reais = input("Digite o valor em Reais (ex: 10): ")
moeda_desejada = input("Digite a moeda desejada (dolar, euro, libra): ")

# 2. Instanciação do socket TCP no cliente
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 3. connect(): Executa o 3-Way Handshake com o servidor antes de enviar dados
cliente.connect((HOST, PORTA))

# 4. Formata e envia a requisição como bytes UTF-8
mensagem = f"{valor_reais},{moeda_desejada}"
cliente.send(mensagem.encode('utf-8'))

# 5. recv(): Bloqueia aguardando a resposta enviada pelo servidor
resposta = cliente.recv(1024).decode('utf-8')
print(f"\n[Resposta do Servidor TCP]: {resposta}")

# 6. Encerra a conexão
cliente.close()