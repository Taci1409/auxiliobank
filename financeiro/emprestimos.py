from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

juros = Decimal("0.055")


def arredondar(valor):
    return valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calcular_emprestimo(capital, meses):
    capital = Decimal(str(capital))
    prestacao = capital * (juros / (1 - (1 + juros) ** -meses))
    prestacao = arredondar(prestacao)
    montante = arredondar(prestacao * meses)
    return prestacao, montante


def menu_emprestimo(id_usuario):
    from conta.meu_banco import obter_beneficio, formatar

    beneficio = obter_beneficio(id_usuario)
    limite_prestacao = beneficio * 0.40

    print("\n=== EMPRÉSTIMO ===")
    print(f"Benefício: {formatar(beneficio)}")
    print(f"Limite máximo da parcela: {formatar(limite_prestacao)}")

    texto_capital = input("Informe o valor do empréstimo: R$ ").strip().replace(".", "").replace(",", ".")
    texto_meses = input("Informe o número de meses: ").strip()

    try:
        capital = Decimal(texto_capital)
        meses = int(texto_meses)
    except (InvalidOperation, ValueError):
        print("Valores inválidos.")
        return

    if capital <= 0 or meses <= 0:
        print("O valor e a quantidade de meses devem ser maiores que zero.")
        return

    prestacao, montante = calcular_emprestimo(capital, meses)

    if float(prestacao) > limite_prestacao:
        print("Empréstimo não aprovado: a parcela supera 40% do benefício.")
        return

    print(f"Parcela: {formatar(float(prestacao))}")
    print(f"Total a pagar: {formatar(float(montante))}")