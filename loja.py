import sqlite3

# Criamos a conexão com o banco e guardamos na variável 'banco'
banco = sqlite3.connect('loja.db')

# Criamos a variável cursor
cursor = banco.cursor()

# Criando a tabela 'vendas' com 5 colunas
cursor.execute("""
CREATE TABLE IF NOT EXISTS vendas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto TEXT,
    quantidade INTEGER,
    preco_unitario REAL,
    cliente TEXT
)
""")

# Inserindo valores na tabela
cursor.execute("INSERT INTO vendas (produto, quantidade, preco_unitario, cliente) VALUES ('Celular', 2, 1500.00, 'João')")
cursor.execute("INSERT INTO vendas (produto, quantidade, preco_unitario, cliente) VALUES ('Laptop', 1, 3000.00, 'Carla')")
cursor.execute("INSERT INTO vendas (produto, quantidade, preco_unitario, cliente) VALUES ('Fone de ouvido', 5, 200.00, 'Ana')")
cursor.execute("INSERT INTO vendas (produto, quantidade, preco_unitario, cliente) VALUES ('Câmera', 1, 1500.00, 'Pedro')")
cursor.execute("INSERT INTO vendas (produto, quantidade, preco_unitario, cliente) VALUES ('Tablet', 3, 900.00, 'Mariana')")

# Enviando os dados
banco.commit()

# 1) Mostrar apenas o produto e o cliente de todas as vendas
cursor.execute("SELECT produto, cliente FROM vendas")
produtos_clientes = cursor.fetchall()
print("Produto e Cliente de todas as vendas:")
for pc in produtos_clientes:
    print(pc)

# 2) Listar todas as vendas feitas pelo cliente "João"
cursor.execute("SELECT * FROM vendas WHERE cliente = 'João'")
vendas_joao = cursor.fetchall()
print("\nVendas feitas pelo cliente João:")
for venda in vendas_joao:
    print(venda)

# 3) Exibir os produtos cujo preço unitário seja maior que 50
cursor.execute("SELECT produto FROM vendas WHERE preco_unitario > 50")
produtos_caro = cursor.fetchall()
print("\nProdutos com preço unitário maior que 50:")
for produto in produtos_caro:
    print(produto)

# Fechando a conexão (opcional, mas recomendado)
banco.close()
