juros = float(0.055)

def emprestimo():
    capital = float(input('Coloque aqui o valor o empréstimo: '))
    meses = int(input('Defina o número de meses do empréstimo: '))
    prestacao = float(capital*(juros/(1-(1+juros)**-meses)))
    montante = (prestacao+(prestacao*0.000001))*meses
    print(f'{prestacao:.2f} em {meses} meses')
    print(f'{montante:.2f}')
    return montante

emprestimo()