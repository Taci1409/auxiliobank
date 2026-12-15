import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from conta.meu_banco import (formatar, ler_valor, consultar_saldo, depositar, sacar,  # noqa: E402
                         listar_movimentacoes, obter_nome, executar_como_usuario)


def menu_movimentacoes(id_usuario):
    nome = obter_nome(id_usuario)

    while True:
        print(f"\n=== Meu Banco: Movimentações | {nome} ===")
        print(f"Saldo atual: {formatar(consultar_saldo(id_usuario))}")
        print("1 - Registrar depósito")
        print("2 - Registrar saque")
        print("3 - Ver movimentações")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            valor = ler_valor("Digite o valor a ser depositado: ")
            if valor is not None:
                print(depositar(id_usuario, valor)[1])

        elif opcao == "2":
            valor = ler_valor("Digite o valor a ser sacado: ")
            if valor is not None:
                print(sacar(id_usuario, valor)[1])

        elif opcao == "3":
            movs = listar_movimentacoes(id_usuario)
            if not movs:
                print("Nenhuma movimentação registrada.")
            else:
                print("=== MOVIMENTAÇÕES ===")
                for m in movs:
                    sinal = "+" if m["tipo"] == "Depósito" else "-"
                    print(f"{m['tipo']:<9} | {sinal}{formatar(m['valor'])}")

        elif opcao == "0":
            print("Obrigado por usar o Meu Banco. Até logo!")
            break

        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")


if __name__ == "__main__":
    executar_como_usuario(menu_movimentacoes)