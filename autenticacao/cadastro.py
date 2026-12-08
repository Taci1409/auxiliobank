from database.conexao  import conectar
import hashlib
import secrets

def cadastrar_usuario():
    print("======= CADASTRO AUXILIOBANK =======")
    
    nome = input("Nome: ").strip()
    idade = input("Idade: ").strip()
    cpf = input("Cpf: ").strip
    senha = input("Senha: ")
    beneficio = input("Valor do benefício").strip()
    
    if not nome or not idade or not cpf or not senha or not beneficio:
        print("Você não preencheu todos os campos!")
        return
    cpf = cpf.replace(".", "").replace("-","").replace(" ","")
    if len(cpf) != 11 or not cpf.isdigit():
        print("CPF inválido")
        return
    