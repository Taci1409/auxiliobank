from emprestimos import *

def desconto():
    desconto = beneficio - prestacao 
    if prestacao > 0 :
        print(f'Será descontado do seu beneficio: {prestacao}R$')
        print(f'Valor do benefício nos próximos meses de beneficio será de:{desconto}R$')
    elif prestacao <= 0:
        print(f'Você não possui descontos em seu beneficio')
    return desconto