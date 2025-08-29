import sqlite3

# Criamos a conexão com o banco e guardamos na variável 'banco'
banco = sqlite3.connect('empresa.db')

# Criamos a variável cursor
cursor = banco.cursor()

# Criando a tabela 'funcionarios' com 5 colunas
cursor.execute("""
CREATE TABLE IF NOT EXISTS funcionarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    cargo TEXT,
    salario REAL,
    departamento TEXT
)
""")

# Inserindo valores na tabela
cursor.execute("INSERT INTO funcionarios (nome, cargo, salario, departamento) VALUES ('Carlos', 'Analista', 3000.00, 'Financeiro')")
cursor.execute("INSERT INTO funcionarios (nome, cargo, salario, departamento) VALUES ('Carla', 'Gerente', 5500.00, 'TI')")
cursor.execute("INSERT INTO funcionarios (nome, cargo, salario, departamento) VALUES ('Ana', 'Desenvolvedora', 4000.00, 'TI')")
cursor.execute("INSERT INTO funcionarios (nome, cargo, salario, departamento) VALUES ('João', 'Assistente', 2200.00, 'RH')")
cursor.execute("INSERT INTO funcionarios (nome, cargo, salario, departamento) VALUES ('Mariana', 'Analista', 3200.00, 'TI')")

# Enviando os dados
banco.commit()

# 1) Listar apenas os nomes e salários de todos os funcionários
cursor.execute("SELECT nome, salario FROM funcionarios")
nomes_salarios = cursor.fetchall()
print("Nomes e salários de todos os funcionários:")
for ns in nomes_salarios:
    print(ns)

# 2) Mostrar todos os dados do funcionário cujo nome é "Carla"
cursor.execute("SELECT * FROM funcionarios WHERE nome = 'Carla'")
dados_carla = cursor.fetchall()
print("\nDados do funcionário chamado Carla:")
for dados in dados_carla:
    print(dados)

# 3) Exibir o nome e cargo de todos os funcionários do departamento "TI"
cursor.execute("SELECT nome, cargo FROM funcionarios WHERE departamento = 'TI'")
funcionarios_ti = cursor.fetchall()
print("\nNome e cargo dos funcionários do departamento TI:")
for ft in funcionarios_ti:
    print(ft)

# Fechando a conexão
