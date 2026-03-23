import mysql.connector

banco = mysql.connector.connect (
     host="10.30.29.162",
     port="3309",
     user="root",
     password="root123"
)

cursor = banco.cursor()

# cursor.execute("CREATE DATABASE anna_manu")

a = 10
while true:
     # cursor.execute("CREATE DATABASE anna_manu (id INT PRIMARY KEY, username VARCHAR(255), email VARCHAR(50), senha VARCHAR(100), idade INT)")
     id_usuario = input ("insira o ID do usuario")
     name = input ("digite seu nome")
     if nome == "SAIR":
          break
     senha = input ("digite sua senha")
     idade = int(input("digite sua idade"))
     
     #Execute o comando de inserir dados na tabela
     cursor.execute(f"INSERT INTO anna_manu VALUES ({id_usuario}), '{name}', '{senha}', {idade})")
     #finalizado a trasação para concluir a inserção do dado
     