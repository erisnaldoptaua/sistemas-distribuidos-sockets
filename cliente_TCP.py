import socket

HOST = '127.0.0.1'
PORTA = 6000

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORTA))

print("=== CONVERSOR DE MOEDAS TCP ===")

while True:

    # Solicitar informações do cliente
    valor_reais = input("\nDigite o valor em Reais (ex: 10): ")
    moeda_desejada = input("Digite a moeda desejada (dolar, euro, libra): ")

    # Envia a requisição de conversão
    mensagem = f"{valor_reais},{moeda_desejada}"
    cliente.send(mensagem.encode('utf-8'))

    # Recebe a resposta do servidor
    resposta = cliente.recv(1024).decode('utf-8')
    print(f"[Resposta do Servidor TCP]: {resposta}")

    # Pergunta ao usuário se deseja continuar
    opcao = input("\nDeseja fazer outra conversão? (s/n): ").strip().lower()
    if opcao != 's':
        # Avisa o servidor que está encerrando
        cliente.send("SAIR".encode('utf-8'))
        break

cliente.close()
print("\n[*] Aplicação encerrada com sucesso.")