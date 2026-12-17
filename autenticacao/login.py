from database.conexao import conectar
from usuario.perfil import exibir_perfil


def fazer_login():
    print("\n======= LOGIN AUXILIOBANK =======")

    usuario = input("Insira seu CPF ou e-mail: ").strip()
    senha = input("Digite sua senha: ")
    cpf_limpo = usuario.replace(".", "").replace("-", "").replace(" ", "")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id_usuario FROM usuarios
        WHERE (cpf = ? OR cpf = ? OR email = ?) AND senha = ?
    """, (usuario, cpf_limpo, usuario, senha))

    dados = cursor.fetchone()
    conexao.close()

    if dados:
        print("\nLogin realizado com sucesso!")
        exibir_perfil(dados)
        return dados[0]

    print("\nCPF, e-mail ou senha incorretos!")
    return None
