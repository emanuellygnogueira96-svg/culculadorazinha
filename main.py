import mysql.conector

# Conexão com o banco
banco = mysql.connector.connect(
     host="10.30.29.183",
     port=3309,
     user="root",
     password="root123"
)

cursor = banco.cursor()

# Criar banco de dados
cursor.execute("CREATE DATABASE IF NOT EXISTS anna_manu")
cursor.execute("USE anna_manu")

# Criar tabela
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuario  (
    id INT AUTO_INCREMENT PRIMARY KEY, 
    username VARCHAR(255), 
    email VARCHAR(50), 
    senha VARCHAR(100), 
    idade INT
)
""")
 
# ------------- FUNÇÕES -------------- #

# Inserir dados
def inserir_dados(username, email, senha, idade):
    comando = "INSERT INTO usuario (username, email, senha, idade) VALUES (%s, %s, %s, %s)"
    valores = (username, email, senha, idade)
    cursor.execute(comando, valores)
    banco.commit()
    print("Usuário cadrastado com sucesso")
    
#Listar dados 
def listar_dados():
    cursor.execute ("SELECT * FROM usuario")
    resultados = cursor.fetchall()
    
    for usuario in resultados:
        print(usuario)

#Deletar usuario
def deleter_usuario(id):
    comando = "DELETE FROM usuario WHERE id = %s"
    cursor.execute(comando, (id, ))
    banco.commit()
    print("Usuario deletado!")
    
#login
def login(email, senha):
    comando = "SELECT * FROM usuario WHERE email = %s AND senha = %s"
    valores = (email, senha)
    cursor.execute(comando, valores)
    resultado = cursor.fetchone()
    
    if resultado:
        print("Login realizado com sucesso!")
    else:
        print("Email ou senha incorretos!")
        
# ----------------MENU------------- #
        
while True:
    print("\n1 - Cadastrar")
    print("2 - Listar")
    print("3 - Deletar")
    print("4 - Login")
    print("0 - Sair")
    
    opcao = input("Escolha: ")
    
    if opcao == "1":
        nome = input("Nome: ")
        email = input("Email: ")
        senha = input("Senha: ")
        inserir_dados(nome, email, senha, idade)
        
    elif opcao == "2": 
        listar_dados()
        
    elif opcao == "3":
        id = int(input("Id para deletar: "))
        deletar_usuario(id)
        
    elif opcao == "4":
        email = input ("Email: ")
        senha = input ("Senha: ")
        login(email, senha)
        
    elif opcao == "0":
        break