from database.conexao import conectar



saldo = 0.0
movimentacoes = []

def formatar(valor):
    return f"R$ {valor:.2f}".replace(".", ",")

def registrar(tipo, valor):
    movimentacoes.append({"tipo": tipo, "valor": valor})

while True:
    print("=== Meu Banco: Movimentações ===")
    print("1 - Registrar depósito")
    print("2 - Registrar saque")
    print("3 - Ver movimentações")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        valor = float(input("Digite o valor a ser depositado: "))
        if valor <= 0:
            print("Valor inválido. O depósito deve ser maior que zero.")
        else:
            saldo = saldo + valor
            registrar("Depósito", valor)
            print(f"Depósito de {formatar(valor)} realizado com sucesso.")

    elif opcao == "2":
        valor = float(input("Digite o valor a ser sacado: "))
        if valor <= 0:
            print("Valor inválido. O saque deve ser maior que zero.")
        elif valor > saldo:
            print("Saldo insuficiente para realizar o saque.")
        else:
            saldo = saldo - valor
            registrar("Saque", valor)
            print(f"Saque de {formatar(valor)} realizado com sucesso.")

    elif opcao == "3":
        if not movimentacoes:
            print("Nenhuma movimentação registrada.")
        else:
            print("=== MOVIMENTAÇÕES ===")
            for m in movimentacoes:
                sinal = "+" if m["tipo"] == "Depósito" else "-"
                print(f"{m['tipo']:<9} | {sinal}{formatar(m['valor'])}")

    elif opcao == "4":
        print("Obrigado por usar o Meu Banco. Até logo!")
        break

    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")