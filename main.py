
from database.conexao import conectar
from database.criacao_tabelas import criar_tabelas
from autenticacao.login import fazer_login
from autenticacao.cadastro import cadastrar_usuario

def exibir_menu():
    print("\n" + "=" * 40)
    print("           AUXILIOBANK")
    print("=" * 40)
    print("1 - Login")
    print("2 - Cadastro")
    print("3 - Sair")
    print("=" * 40)


def iniciar_sistema():
    conexao = conectar()

    if conexao:
        print("Conexão com o banco de dados realizada com sucesso!")
        conexao.close()

    criar_tabelas()

    while True:
        exibir_menu()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            fazer_login()

        elif opcao == "2":
            cadastrar_usuario()

        elif opcao == "3":
            print("\nObrigado por utilizar o AuxilioBank!")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    iniciar_sistema()
