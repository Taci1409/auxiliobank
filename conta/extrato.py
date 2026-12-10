from database.conexao import conectar

from datetime import datetime

extrato = []


def formatar(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


def registrar(tipo, valor):
    """Guarda uma movimentação no extrato."""
    movimentacao = {
        "tipo": tipo,
        "valor": valor,
        "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
    }
    extrato.append(movimentacao)


def mostrar_extrato(filtro=None):
    """Mostra o extrato. Se tiver filtro, mostra só aquele tipo."""
    print("\n--- EXTRATO ---")
    encontrou = False

    for m in extrato:
        if filtro is None or m["tipo"] == filtro:
            sinal = "+" if m["tipo"] == "Depósito" else "-"
            print(f"{m['data']} | {m['tipo']:<9} | {sinal}{formatar(m['valor'])}")
            encontrou = True

    if not encontrou:
        print("Nenhuma movimentação encontrada.")


def mostrar_resumo():
    """Mostra o total de entradas, saídas e o saldo."""
    entradas = 0
    saidas = 0

    for m in extrato:
        if m["tipo"] == "Depósito":
            entradas = entradas + m["valor"]
        else:
            saidas = saidas + m["valor"]

    print("\n--- RESUMO ---")
    print(f"Total de entradas: {formatar(entradas)}")
    print(f"Total de saídas:   {formatar(saidas)}")
    print(f"Saldo do período:  {formatar(entradas - saidas)}")


while True:
    print("=== MEU BANCO: EXTRATO ===")
    print("1 - Ver extrato completo")
    print("2 - Ver só depósitos")
    print("3 - Ver só saques")
    print("4 - Ver resumo")
    print("5 - Registrar depósito")
    print("6 - Registrar saque")
    print("7 - Sair")

    opcao = input("Digite a opção desejada: ")

    if opcao == "1":
        mostrar_extrato()
    elif opcao == "2":
        mostrar_extrato("Depósito")
    elif opcao == "3":
        mostrar_extrato("Saque")
    elif opcao == "4":
        mostrar_resumo()
    elif opcao == "5":
        valor = float(input("Valor do depósito: R$ "))
        registrar("Depósito", valor)
        print("Depósito registrado!")
    elif opcao == "6":
        valor = float(input("Valor do saque: R$ "))
        registrar("Saque", valor)
        print("Saque registrado!")
    elif opcao == "7":
        print("Obrigado por usar o meu Banco. Até logo!")
        break
    else:
        print("Opção inválida. Tente novamente.")