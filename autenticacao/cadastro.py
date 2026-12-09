
from database.conexao import conectar
import sqlite3


def cadastrar_usuario():
    print("\n======= CADASTRO AUXILIOBANK =======")

    nome = input("Nome completo: ").strip()
    cpf = input("CPF: ").strip()
    data_nascimento = input("Data de nascimento: ").strip()
    email = input("E-mail: ").strip()
    telefone = input("Telefone: ").strip()
    senha = input("Senha: ")

    if not all([nome, cpf, data_nascimento, email, telefone, senha]):
        print("Preencha todos os campos!")
        return

    cpf = cpf.replace(".", "").replace("-", "").replace(" ", "")

    if len(cpf) != 11 or not cpf.isdigit():
        print("CPF inválido!")
        return

    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            INSERT INTO usuarios
            (nome, cpf, data_nascimento, email, telefone, senha)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (nome, cpf, data_nascimento, email, telefone, senha))

        conexao.commit()
        print("\nCadastro realizado com sucesso!")

    except sqlite3.IntegrityError:
        print("\nCPF já cadastrado!")

    finally:
        conexao.close()
