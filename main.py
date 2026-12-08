from database.conexao import conectar

conexao = conectar()

if conexao:
    print("Conexão com o banco de dados realizada com sucesso!")

conexao.close()


from database.criacao_tabelas import criar_tabelas


def exibir_menu():
    print("\n" + "=" * 40)
    print("           AUXILIOBANK")
    print("=" * 40)
    print("1 - Login")
    print("2 - Cadastro")
    print("3 - Sair")
    print("=" * 40)


def iniciar_sistema():
    criar_tabelas()

    while True:
        exibir_menu()

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("\nFuncionalidade de login em desenvolvimento.")

        elif opcao == "2":
            print("\nFuncionalidade de cadastro em desenvolvimento.")

        elif opcao == "3":
            print("\nObrigado por utilizar o AuxilioBank!")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    iniciar_sistema()
