from database.conexao import conectar
from database.criacao_tabelas import criar_tabelas
from autenticacao.login import fazer_login
from autenticacao.cadastro import cadastrar_usuario
from conta.saldo import menu_saldo
from conta.movimentacoes import menu_movimentacoes
from conta.extrato import menu_extrato
from conta.meu_banco import obter_nome, obter_beneficio
from financeiro.emprestimos import menu_emprestimo
from previdencia.calendario import calendario
from previdencia.noticias import noticia
from seguranca.alerta import exibir_alertas


def exibir_menu():
    print("\n" + "=" * 40)
    print("           AUXILIOBANK")
    print("=" * 40)
    print("1 - Login")
    print("2 - Cadastro")
    print("3 - Sair")
    print("=" * 40)


def exibir_perfil_usuario(id_usuario):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute("""
            SELECT nome, cpf, data_nascimento, email, telefone, beneficio
            FROM usuarios WHERE id_usuario = ?
        """, (id_usuario,))
        dados = cursor.fetchone()
    finally:
        conexao.close()

    if not dados:
        print("Usuário não encontrado.")
        return

    print("\n======= MEU PERFIL =======")
    print(f"Nome: {dados[0]}")
    print(f"CPF: {dados[1]}")
    print(f"Data de nascimento: {dados[2]}")
    print(f"E-mail: {dados[3]}")
    print(f"Telefone: {dados[4]}")
    print(f"Benefício: R$ {dados[5]:,.2f}".replace(".", "-").replace(",", ".").replace("-", ","))


def exibir_menu_bancario(id_usuario):
    nome = obter_nome(id_usuario)

    while True:
        print("\n" + "=" * 40)
        print(f"        MEU BANCO | {nome}")
        print("=" * 40)
        print("1 - Saldo")
        print("2 - Movimentações")
        print("3 - Extrato")
        print("4 - Meu perfil")
        print("5 - Empréstimo")
        print("6 - Notícias")
        print("7 - Calendário de pagamento")
        print("8 - Meus alertas")
        print("0 - Sair do Meu Banco")
        print("=" * 40)

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            menu_saldo(id_usuario)
        elif opcao == "2":
            menu_movimentacoes(id_usuario)
        elif opcao == "3":
            menu_extrato(id_usuario)
        elif opcao == "4":
            exibir_perfil_usuario(id_usuario)
        elif opcao == "5":
            menu_emprestimo(id_usuario)
        elif opcao == "6":
            noticia()
        elif opcao == "7":
            conexao = conectar()
            try:
                cursor = conexao.cursor()
                cursor.execute("SELECT cpf FROM usuarios WHERE id_usuario = ?", (id_usuario,))
                linha = cursor.fetchone()
            finally:
                conexao.close()

            if linha:
                print(f"\nData prevista para pagamento: {calendario(linha[0])}")
        elif opcao == "8":
            exibir_alertas(id_usuario)
        elif opcao == "0":
            break
        else:
            print("\nOpção inválida. Tente novamente.")


def iniciar_sistema():
    conexao = conectar()

    if conexao:
        print("Conexão com o banco de dados realizada com sucesso!")
        conexao.close()

    criar_tabelas()

    while True:
        exibir_menu()

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            id_usuario = fazer_login()
            if id_usuario is not None:
                exibir_menu_bancario(id_usuario)

        elif opcao == "2":
            cadastrar_usuario()

        elif opcao == "3":
            print("\nObrigado por utilizar o AuxilioBank!")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    iniciar_sistema()
