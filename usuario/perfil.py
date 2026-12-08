from previdencia.calendario import exibir_calendario
from previdencia.noticias import exibir_noticias

def exibir_perfil(dados):
    print ("\n ======= MEU PERFIL =======")
    
    print("Nome:{dados[1]}")
    print("Idade:{dados[2]}")
    print("Usuario:{dados[3]}")
    print("CPF:{dados[4]}")
    
    print ("\n ======= MINHA CONTA =======")
    print("Benefício:  R$ {dados[6]:.2f}")
    print("Saldo: R$ {dados[7]:.2f}")
    
    print ("\n ======= INFORMAÇÕES =======")
    
    print("\n ----NOTÍCIAS---- ")
    exibir_noticias()
    
    print("\n ----CALENDÁRIO---- ")
    exibir_calendario()
    
    print("\n ===========================")