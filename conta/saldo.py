from database.conexao import conectar



saldo = 1500.00

def formatar(valor):
    return f"R$ {valor:.2f}".replace(".", ",")

while True:
    print("=== Meu Banco ===")
    print("1 - Consultar saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print(f"Seu saldo atual é: {formatar(saldo)}")

    elif opcao == "2":
        valor = float(input("Digite o valor a ser depositado: "))
        if valor <= 0:
            print("Valor inválido. O depósito deve ser maior que zero.")
        else:
            saldo = saldo + valor
            print(f"Depósito de {formatar(valor)} realizado com sucesso.")

    elif opcao == "3":
        valor = float(input("Digite o valor a ser sacado: "))
        if valor <= 0:
            print("Valor inválido. O saque deve ser maior que zero.")
        elif valor > saldo:
            print("Saldo insuficiente para realizar o saque.")
        else:
            saldo = saldo - valor
            print(f"Saque de {formatar(valor)} realizado com sucesso.")

    elif opcao == "4":
        print("Obrigado por usar o Meu Banco. Até logo!")
        break

    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")
