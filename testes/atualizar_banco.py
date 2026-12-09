
from database.conexao import conectar


conexao = conectar()
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS alertas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario_id INTEGER NOT NULL,
        mensagem TEXT NOT NULL,
        data_hora DATETIME DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
    )
""")

cursor.execute("PRAGMA table_info(alertas)")
colunas = [coluna[1] for coluna in cursor.fetchall()]

if "usuario_id" not in colunas:
    cursor.execute("ALTER TABLE alertas ADD COLUMN usuario_id INTEGER")

if "mensagem" not in colunas:
    cursor.execute("ALTER TABLE alertas ADD COLUMN mensagem TEXT")

if "data_hora" not in colunas:
    cursor.execute("ALTER TABLE alertas ADD COLUMN data_hora DATETIME")

conexao.commit()
conexao.close()

print("Tabela de alertas criada ou atualizada!")
