from decimal import Decimal

def ler_valor(mensagem):
    
    valor = Decimal(
        input(mensagem).replace(",",'.')
    )
    if not valor.is_finite() or valor <= 0:
        raise ValueError("Valor inválido")
    
    centavos = valor * 100
    
    if centavos != centavos.to_integral_value():
        raise ValueError("Use até duas casas decimais.")
    
    return int(centavos)

def formatar_valor(valor):
    return f"R$ {Decimal(valor)/100:.2f}"
