
from previdencia.calendario import calendario
from previdencia.noticias import noticia
from seguranca.alerta import exibir_alertas


def exibir_perfil(dados):
    print("\n======= MEU PERFIL =======")

    print(f"Nome: {dados[1]}")
    print(f"CPF: {dados[2]}")
    print(f"Data de nascimento: {dados[3]}")
    print(f"E-mail: {dados[4]}")
    print(f"Telefone: {dados[5]}")

    print("\n======= INFORMAÇÕES =======")

    print("\n---- NOTÍCIAS ----")
    noticia()
    
    print("\n---- CALENDÁRIO DE PAGAMENTO ----")
    data_pagamento = calendario(dados[2])

    print(f"Data prevista para pagamento: {data_pagamento}")

    print("\n======= SEGURANÇA =======")

    while True:
        print("\n1 - Consultar meus alertas")
        print("0 - Sair do perfil")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            exibir_alertas(dados[0])

        elif opcao == "0":
            print("Saindo do perfil...")
            break

        else:
            print("Opção inválida!")
