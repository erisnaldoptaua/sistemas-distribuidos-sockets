import socket
import random

servidor_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

HOST = '127.0.0.1'
PORTA = 7000
servidor_udp.bind((HOST, PORTA))

print(f"[*] Servidor Conversor UDP rodando em {HOST}:{PORTA}...")

while True:
    dados, endereco_cliente = servidor_udp.recvfrom(1024)
    mensagem = dados.decode('utf-8')

    # Se o cliente enviou mensagem de saída, apenas registra no terminal
    if mensagem.strip().upper() == "SAIR":
        print(f"[*] Cliente {endereco_cliente} finalizou as operações.")
        continue

    print(f"[+] Datagrama UDP recebido de: {endereco_cliente}")
    
    try:
        valor_str, moeda = mensagem.split(',')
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
            resposta = f"Erro: Moeda '{moeda}' não suportada."

    except Exception as e:
        resposta = f"Erro no formato dos dados enviados: {e}"

    servidor_udp.sendto(resposta.encode('utf-8'), endereco_cliente)