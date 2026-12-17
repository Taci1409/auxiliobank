from emprestimos import *

def desconto():
    desconto = beneficio - prestacao 
    if prestacao > 0 :
        print(f'Será descontado do seu beneficio: {prestacao}R$')
        print(f'Valor do benefício após o desconto, será de:{desconto}R$')
    elif prestacao <= 0:
        print(f'Você não possui descontos em seu beneficio')
    return desconto