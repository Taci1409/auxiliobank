
from database.conexao import conectar
from usuario.perfil import exibir_perfil


def fazer_login():
    print("\n======= LOGIN AUXILIOBANK =======")

    usuario = input("Insira seu CPF ou e-mail: ").strip()
    senha = input("Digite sua senha: ")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT * FROM usuarios
        WHERE (cpf = ? OR email = ?) AND senha = ?
    """, (usuario, usuario, senha))

    dados = cursor.fetchone()

    conexao.close()

    if dados:
        print("\nLogin realizado com sucesso!")
        exibir_perfil(dados)
    else:
        print("\nCPF, e-mail ou senha incorretos!")
