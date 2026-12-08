from database.conexao  import conectar
import sqlite3

def cadastrar_usuario():
    print("\n======= CADASTRO AUXILIOBANK =======")
    
    nome = input("Nome: ").strip()
    idade = input("Idade: ").strip()
    usuario = input("Nome de usuário:").strip()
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
    try: 
        idade = int(idade)
        beneficio = int(beneficio)
        
        if idade <=0 or beneficio <= 0:
            print("Informe valores válidos")
            return
    except ValueError:
        print("Idade e benefícios devem ser número.")
        return
    conexao = conectar()
    cursor = conexao.cursor()
    
    try:
        cursor.execute("""
            INSERT INTO usuarios(nome, idade, usuario, cpf, senha, beneficio)
            VALUES (?,?,?,?,?,?)""",
            (nome, idade, usuario, cpf, senha, beneficio ))
        
        conexao.commit()
        print("Cadastro realizado com sucesso")
        
    except sqlite3.IntegrityError:
        print("CPF ou nome de usuário já cadastrado!")
    finally:
        conexao.close