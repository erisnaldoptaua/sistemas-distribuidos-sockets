import socket
import random

# 1. Criação do socket IPv4 (AF_INET) e orientado a conexão (SOCK_STREAM = TCP)
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

HOST = '127.0.0.1'
PORTA = 6000

# 2. Vínculo do IP e Porta ao socket de escuta
servidor.bind((HOST, PORTA))

# 3. Define o socket em modo passivo (aguardando conexões)
servidor.listen(5)
print(f"[*] Servidor Conversor TCP rodando em {HOST}:{PORTA}...")

while True:
    # 4. accept(): Bloqueia e aguarda a conexão do cliente.
    # Retorna um NOVO socket exclusivo para trocar dados com esse cliente.
    socket_cliente, (ip_cliente, porta_cliente) = servidor.accept()
    print(f"[+] Conexão TCP estabelecida com: {ip_cliente}:{porta_cliente}")

    try:
        # Loop interno para manter a MESMA conexão aberta enquanto o cliente desejar
            while True:
                # 5. recv(): Recebe a string formatada enviada pelo cliente (ex: "10.00,dolar")
                dados = socket_cliente.recv(1024).decode('utf-8')
        
                if dados:
                    # Separa o valor numérico do nome da moeda recebida
                    valor_str, moeda = dados.split(',')
                    valor_reais = float(valor_str)

                    # Simula a cotação atual gerando um número aleatório (requisito do trabalho)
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

                # 6. send(): Envia a resposta calculada pelo socket de dados dedicado
                socket_cliente.send(resposta.encode('utf-8'))

    except Exception as e:
        print(f"[-] Erro ao processar requisição: {e}")
    finally:
        # 7. Encerra a conexão síncrona TCP com este cliente
        socket_cliente.close()
        print(f"[-] Conexão com {ip_cliente}:{porta_cliente} encerrada.\n")