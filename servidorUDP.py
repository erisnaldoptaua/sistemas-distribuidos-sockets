import socket
import random

# 1. Criação do socket UDP (SOCK_DGRAM = Datagrama do Usuário)
servidor_udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

HOST = '127.0.0.1'
PORTA = 7000

# 2. Vincula a porta de escuta. NOTA: Em UDP NÃO HÁ listen() nem accept()!
servidor_udp.bind((HOST, PORTA))

print(f"[*] Servidor Conversor UDP rodando em {HOST}:{PORTA}...")

while True:
    # 3. recvfrom(): Aguarda a chegada de um datagrama independente.
    # Retorna os DADOS e o ENDEREÇO (IP, Porta) de quem enviou em uma única chamada.
    dados, endereco_cliente = servidor_udp.recvfrom(1024)
    
    print(f"[+] Datagrama UDP recebido de: {endereco_cliente}")
    
    mensagem = dados.decode('utf-8')
    try:
        valor_str, moeda = mensagem.split(',')
        valor_reais = float(valor_str)

        # Cotações randômicas simuladas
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

    # 4. sendto(): Em UDP não existe fluxo contínuo. É preciso enviar explicitamente 
    # informando o endereço de destino (IP, Porta) capturado no recvfrom.
    servidor_udp.sendto(resposta.encode('utf-8'), endereco_cliente)