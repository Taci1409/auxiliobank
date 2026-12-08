from database.conexao import conectar
from usuario.perfil import exibir_perfil

def fazer_login():
    print("\n ======= LOGIN AUXILIOBANK =======")
    usuario = input("Insira seu CPF ou e-mail")
    senha = input("Digite sua senha:")
    
    conexao = conectar()
    cursor = conexao.cursor()
    
    cursor.execute("""
        SELECT * FROM  usuarios
        WHERE (cpf = ? OR usuario = ?) AND senha = ?"""),
    (usuario, usuario, senha)
    dados = cursor.close()
    
    if dados:
        print("Login realizado com sucesso!")
        exibir_perfil(dados)
    else:
        print("CPF, usuario ou senha incorretos!")
        