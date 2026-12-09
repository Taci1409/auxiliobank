from database.conexao import conectar


def criar_tabelas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.executescript("""

        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT UNIQUE NOT NULL,
            idade INTEGER NOT NULL,
            usuario TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            beneficio INTEGER NOT NULL,
            saldo INTEGER DEFAULT 0 CHECK (saldo >= 0)
        );

        CREATE TABLE IF NOT EXISTS movimentacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            tipo TEXT NOT NULL,
            valor INTEGER NOT NULL CHECK (valor > 0),
            data DATETIME DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (usuario_id)
                REFERENCES usuarios(id)
        );

        CREATE TABLE IF NOT EXISTS emprestimos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            valor INTEGER NOT NULL,
            parcelas INTEGER NOT NULL,
            taxa REAL NOT NULL,
            total INTEGER NOT NULL,
            parcela INTEGER NOT NULL,

            FOREIGN KEY (usuario_id)
                REFERENCES usuarios(id)
        );

        CREATE TABLE IF NOT EXISTS descontos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            descricao TEXT NOT NULL,
            valor INTEGER NOT NULL CHECK (valor > 0),

            FOREIGN KEY (usuario_id)
                REFERENCES usuarios(id)
        );

        CREATE TABLE IF NOT EXISTS alertas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario_id INTEGER NOT NULL,
            mensagem TEXT NOT NULL,
            data_hora DATETIME DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (usuario_id)
                REFERENCES usuarios(id)
        );

    """)

    conexao.commit()
    conexao.close()

    print("Tabelas criadas com sucesso!")


if __name__ == "__main__":
    criar_tabelas()
