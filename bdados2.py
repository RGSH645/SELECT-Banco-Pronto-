import sqlite3

#CRIAMOS  A CONEXÃO COM O BANCO E GUARDAMOS NA VARIAVEL 'BANCO'
banco = sqlite3.connect('banco.db')


#CRIAMOS A VARIAVEL CURSOR E COLOCAMOS EM UMA VARIAVEL
cursor = banco.cursor()


#CRIANDO A TABELA PESSOAS COM OS CAMPOS NECESSARIOS 
# cursor.execute("CREATE TABLE pessoas (nome text,idade integrar, email text)")



#INSERINDO NA TABELA DESEJADA OS VALORE
cursor.execute("INSERT INTO  pessoas VALUES('Santana',50, ' santana@gmail.com')")


#ENVIANDO OS DADOS 
banco.commit()

#PRINTAR A INFORMAÇÃO 
cursor.execute("SELECT * FROM pessoas")
print(cursor.fetchall())












