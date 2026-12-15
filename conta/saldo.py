import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from conta.meu_banco import (formatar, ler_valor, consultar_saldo, depositar, sacar,  # noqa: E402
                         obter_nome, executar_como_usuario)


def menu_saldo(id_usuario):
    nome = obter_nome(id_usuario)

    while True:
        print(f"\n=== Meu Banco | {nome} ===")
        print("1 - Consultar saldo")
        print("2 - Depositar")
        print("3 - Sacar")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print(f"Seu saldo atual é: {formatar(consultar_saldo(id_usuario))}")

        elif opcao == "2":
            valor = ler_valor("Digite o valor a ser depositado: ")
            if valor is not None:
                print(depositar(id_usuario, valor)[1])

        elif opcao == "3":
            valor = ler_valor("Digite o valor a ser sacado: ")
            if valor is not None:
                print(sacar(id_usuario, valor)[1])

        elif opcao == "0":
            print("Obrigado por usar o Meu Banco. Até logo!")
            break

        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")


if __name__ == "__main__":
    executar_como_usuario(menu_saldo)