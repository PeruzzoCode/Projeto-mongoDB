from pymongo import MongoClient
from datetime import datetime
import random
import time

IP_BANCO = "localhost"

PORTA_LIDER = "27017"
PORTA_RESERVA = "27018"
NOME_REPLICA_SET = "rs_escribas" 

URI_CONEXAO = f"mongodb://{IP_BANCO}:{PORTA_LIDER},{IP_BANCO}:{PORTA_RESERVA}/?replicaSet={NOME_REPLICA_SET}"

print("🍕 Conectando ao cluster de Escribas (Modo Resiliência)...")

client = MongoClient(URI_CONEXAO, serverSelectionTimeoutMS=5000)

db = client["delivery"]
colecao = db["pedidos"]

pizzas = {
    "Calabresa": 45.90,
    "Frango": 52.00,
    "Portuguesa": 49.90,
    "4 Queijos": 58.50,
    "Chocolate": 39.90
}

clientes = [
    "João", "Maria", "Carlos", "Ana", "Pedro",
    "Fernanda", "Lucas", "Juliana", "Rafael", "Camila"
]

print("🚀 Sistema pronto. Enviando pedidos... derrube o Líder quando quiser!")
print("-" * 40)

while True:
    try:
    
        cliente = random.choice(clientes)

        sabor = random.choice(list(pizzas.keys()))

        preco = pizzas[sabor]

        pedido = {
            "cliente": cliente,
            "pizza": sabor,
            "valor": preco,
            "timestamp": datetime.now().isoformat()
        }

        colecao.insert_one(pedido)

        print("✅ Pedido enviado com sucesso:")
        print(pedido)
        print("-" * 40)

        time.sleep(2)

    except Exception as erro:
        print("\n🚨 ALERTA DE INSTABILIDADE: O Escriba Líder caiu ou está inacessível!")
        print(f"Detalhe do erro: {erro}")
        print("Aguardando eleição do Escriba Reserva... Tentando novamente em 5 segundos.\n")
        print("-" * 40)
        time.sleep(5)
