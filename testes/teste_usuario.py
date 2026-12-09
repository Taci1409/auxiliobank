from database.conexao import conectar

conexao = conectar()
cursor = conexao.cursor()

cursor.execute("""
    INSERT INTO usuarios (nome, cpf, senha)
    VALUES (?, ?, ?)
""", ("Usuário Teste", "12345678900", "1234"))

conexao.commit()

print("Usuário cadastrado com sucesso!")
print("ID do usuário:", cursor.lastrowid)

conexao.close()