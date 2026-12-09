from database.conexao import conectar

conexao = conectar()
cursor = conexao.cursor()

print("\n===== USUÁRIOS =====")
cursor.execute("SELECT id_usuario, nome FROM usuarios")

for usuario in cursor.fetchall():
    print(usuario)

print("\n===== ALERTAS =====")
cursor.execute("""
    SELECT id_alerta, id_usuario, descricao
    FROM alertas
""")

for alerta in cursor.fetchall():
    print(alerta)

conexao.close()