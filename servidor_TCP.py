import socket
import random

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

HOST = '127.0.0.1'
PORTA = 6000

servidor.bind((HOST, PORTA))
servidor.listen(5)
print(f"[*] Servidor Conversor TCP rodando em {HOST}:{PORTA}...")

while True:
    socket_cliente, (ip_cliente, porta_cliente) = servidor.accept()
    print(f"[+] Conexão TCP estabelecida com: {ip_cliente}:{porta_cliente}")

    try:
        # Loop interno para manter a MESMA conexão aberta enquanto o cliente desejar
        while True:
            dados = socket_cliente.recv(1024).decode('utf-8')
            
            # Se o cliente enviou o comando de saída ou fechou a conexão
            if not dados or dados.strip().upper() == "SAIR":
                print(f"[*] Cliente {ip_cliente}:{porta_cliente} solicitou encerramento.")
                break

            valor_str, moeda = dados.split(',')
            valor_reais = float(valor_str)

            cotacoes = {
                "dolar": round(random.uniform(5.0, 5.8), 2),
                "euro": round(random.uniform(5.5, 6.3), 2),
                "libra": round(random.uniform(6.5, 7.2), 2)
            }

            moeda_norm = moeda.lower().strip()
            if moeda_norm in cotacoes:
                taxa = cotacoes[moeda_norm]
                valor_convertido = round(valor_reais / taxa, 2)
                resposta = f"R$ {valor_reais:.2f} equivale a {valor_convertido:.2f} {moeda.upper()} (Cotação simulada: R$ {taxa})"
            else:
                resposta = f"Erro: Moeda '{moeda}' não suportada. Escolha: dolar, euro ou libra."

            socket_cliente.send(resposta.encode('utf-8'))

    except Exception as e:
        print(f"[-] Erro ao processar requisição: {e}")
    finally:
        socket_cliente.close()
        print(f"[-] Conexão com {ip_cliente}:{porta_cliente} encerrada.\n")