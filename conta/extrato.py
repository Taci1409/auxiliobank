import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from conta.meu_banco import (formatar, ler_valor, consultar_saldo, depositar, sacar,  # noqa: E402
                         listar_movimentacoes, totais, obter_nome,
                         executar_como_usuario)


def mostrar_extrato(id_usuario, filtro=None):
    """Mostra o extrato. Se tiver filtro, mostra só aquele tipo."""
    print("\n--- EXTRATO ---")
    movs = listar_movimentacoes(id_usuario, filtro)

    if not movs:
        print("Nenhuma movimentação encontrada.")
        return

    for m in movs:
        sinal = "+" if m["tipo"] == "Depósito" else "-"
        print(f"{m['data']} | {m['tipo']:<9} | {sinal}{formatar(m['valor'])}")
    print(f"\nSaldo atual: {formatar(consultar_saldo(id_usuario))}")


def mostrar_resumo(id_usuario):
    """Mostra o total de entradas, saídas e o saldo."""
    entradas, saidas = totais(id_usuario)
    print("\n--- RESUMO ---")
    print(f"Total de entradas: {formatar(entradas)}")
    print(f"Total de saídas:   {formatar(saidas)}")
    print(f"Saldo atual:       {formatar(consultar_saldo(id_usuario))}")


def menu_extrato(id_usuario):
    nome = obter_nome(id_usuario)

    while True:
        print(f"\n=== MEU BANCO: EXTRATO | {nome} ===")
        print("1 - Ver extrato completo")
        print("2 - Ver só depósitos")
        print("3 - Ver só saques")
        print("4 - Ver resumo")
        print("5 - Registrar depósito")
        print("6 - Registrar saque")
        print("0 - Voltar")

        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            mostrar_extrato(id_usuario)
        elif opcao == "2":
            mostrar_extrato(id_usuario, "Depósito")
        elif opcao == "3":
            mostrar_extrato(id_usuario, "Saque")
        elif opcao == "4":
            mostrar_resumo(id_usuario)
        elif opcao == "5":
            valor = ler_valor("Valor do depósito: R$ ")
            if valor is not None:
                print(depositar(id_usuario, valor)[1])
        elif opcao == "6":
            valor = ler_valor("Valor do saque: R$ ")
            if valor is not None:
                print(sacar(id_usuario, valor)[1])
        elif opcao == "0":
            print("Obrigado por usar o Meu Banco. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    executar_como_usuario(menu_extrato)