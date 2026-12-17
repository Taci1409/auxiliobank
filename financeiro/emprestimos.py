from decimal import Decimal, ROUND_HALF_UP
from autenticacao.cadastro import beneficio

juros = Decimal(0.0181)
prestacaomax= 0.40*beneficio
mesesmax = 84

def arredondar(valor):
    return valor.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

def emprestimo():
    capital = Decimal(input('Coloque aqui o valor do empréstimo: '))
    meses = int(input('Defina o número de meses do empréstimo: '))
    prestacao = capital * (juros / (1 - (1 + juros) ** -meses))
    prestacao = arredondar(prestacao)
    montante = arredondar(prestacao * meses)
    if prestacao > prestacaomax:
        print(f'Emprestimo não aprovado. Valor acima do limite de prestações, seu limite máximo é de: {prestacaomax}R$ e o prazo máximo são {mesesmax} prestações.')
    elif meses > mesesmax:
        print(f'Emprestimo não aprovado. Quantidade de meses não aprovados, quantidade de meses aprovados: {mesesmax} meses')
    elif prestacao < prestacaomax and meses <= mesesmax:
        print(f'{prestacao} em {meses} meses')
        print(f'{montante}')
    return montante
