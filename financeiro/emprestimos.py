from decimal import Decimal, ROUND_HALF_UP

juros = Decimal(0.055)

def arredondar(valor):
    return valor.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

def emprestimo():
    capital = Decimal(input('Coloque aqui o valor do empréstimo: '))
    meses = int(input('Defina o número de meses do empréstimo: '))

    prestacao = capital * (juros / (1 - (1 + juros) ** -meses))
    prestacao = arredondar(prestacao)
    montante = arredondar(prestacao * meses)

    print(f'{prestacao} em {meses} meses')
    print(f'{montante}')
    return montante

emprestimo()