# Lista de compras (cada item é um dicionário)
compras = [
    {"produto": "Arroz",  "quantidade": 2,  "preco": 20.00},
    {"produto": "Feijão", "quantidade": 1,  "preco": 8.00},
    {"produto": "Leite",  "quantidade": 3,  "preco": 5.00},
    {"produto": "Pão",    "quantidade": 10, "preco": 0.50},
    {"produto": "Café",   "quantidade": 1,  "preco": 12.00}
]

# Exibir todos os itens
print("Itens comprados:")
for item in compras:
    print(f"Produto: {item['produto']} | Quantidade: {item['quantidade']} | Preço: R$ {item['preco']:.2f}")

# Calcular total gasto
total_gasto = 0
for item in compras:
    total_gasto += item['quantidade'] * item['preco']

# Descobrir produto mais caro e maior quantidade
mais_caro = compras[0]
maior_qtd = compras[0]
for item in compras:
    if item['preco'] > mais_caro['preco']:
        mais_caro = item
    if item['quantidade'] > maior_qtd['quantidade']:
        maior_qtd = item

# Resumo da compra
print("\nResumo da Compra:")
print(f"Total de itens diferentes: {len(compras)}")
print(f"Total gasto: R$ {total_gasto:.2f}")
print(f"Produto mais caro: {mais_caro['produto']} (R$ {mais_caro['preco']:.2f})")
print(f"Produto com maior quantidade: {maior_qtd['produto']} ({maior_qtd['quantidade']} unidades)")
