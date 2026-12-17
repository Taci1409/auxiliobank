from database.conexao import conectar
import sqlite3


def cadastrar_usuario():
    print("\n======= CADASTRO AUXILIOBANK =======")

    nome = input("Nome completo: ").strip()
    cpf = input("CPF: ").strip()
    data_nascimento = input("Data de nascimento: ").strip()
    email = input("E-mail: ").strip()
    telefone = input("Telefone: ").strip()
    beneficio = input("Benefício (R$): ").strip().replace(".", "").replace(",", ".")
    senha = input("Senha: ")

    if not all([nome, cpf, data_nascimento, email, telefone, beneficio, senha]):
        print("Preencha todos os campos!")
        return

    cpf = cpf.replace(".", "").replace("-", "").replace(" ", "")

    if len(cpf) != 11 or not cpf.isdigit():
        print("CPF inválido!")
        return

    try:
        beneficio = float(beneficio)
    except ValueError:
        print("Benefício inválido!")
        return

    if beneficio < 0:
        print("O benefício não pode ser negativo!")
        return

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            INSERT INTO usuarios
            (nome, cpf, data_nascimento, email, telefone, beneficio, senha)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (nome, cpf, data_nascimento, email, telefone, beneficio, senha))

        conexao.commit()
        print("\nCadastro realizado com sucesso!")

    except sqlite3.IntegrityError:
        print("\nCPF já cadastrado!")

    finally:
        conexao.close()
