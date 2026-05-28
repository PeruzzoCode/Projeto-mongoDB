from pymongo import MongoClient
from datetime import datetime
import random
import time

# IP do computador do parceiro
# #IP_BANCO = "10.68.20.25" 
# #IP_BANCO = "10.69.20.160" 
#IP_BANCO = "localhost"
IP_BANCO = "172.20.10.2:27017"

try:

    # conexão MongoDB
    client = MongoClient(
        f"mongodb://{IP_BANCO}",
        serverSelectionTimeoutMS=5000
    )

    # banco e coleção
    db = client["delivery"]
    colecao = db["pedidos"]

    # tabela de pizzas e preços fixos
    pizzas = {
        "Calabresa": 45.90,
        "Frango": 52.00,
        "Portuguesa": 49.90,
        "4 Queijos": 58.50,
        "Chocolate": 39.90
    }

    # lista de clientes
    clientes = [
        "João",
        "Maria",
        "Carlos",
        "Ana",
        "Pedro",
        "Fernanda",
        "Lucas",
        "Juliana",
        "Rafael",
        "Camila"
    ]

    while True:

        # escolhe cliente aleatório
        cliente = random.choice(clientes)

        # escolhe pizza aleatória
        sabor = random.choice(list(pizzas.keys()))

        # pega preço fixo da pizza
        preco = pizzas[sabor]

        # cria documento JSON
        pedido = {
            "cliente": cliente,
            "pizza": sabor,
            "valor": preco,
            "timestamp": datetime.now().isoformat()
        }

        # envia para MongoDB
        colecao.insert_one(pedido)

        # mostra no terminal
        print("Pedido enviado:")
        print(pedido)
        print("-" * 40)

        # espera 2 segundos
        time.sleep(2)

except Exception as erro:
    print("ERRO DE CONEXÃO:")
    print(erro)