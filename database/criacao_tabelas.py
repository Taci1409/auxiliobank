from database.conexao import conectar


def criar_tabelas():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.executescript("""

        CREATE TABLE IF NOT EXISTS usuarios (
            id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cpf TEXT NOT NULL UNIQUE,
            data_nascimento TEXT,
            email TEXT,
            telefone TEXT,
            senha TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS contas (
            id_conta INTEGER PRIMARY KEY AUTOINCREMENT,
            id_usuario INTEGER NOT NULL UNIQUE,
            saldo REAL NOT NULL DEFAULT 0,
            FOREIGN KEY (id_usuario)
                REFERENCES usuarios(id_usuario)
        );

        CREATE TABLE IF NOT EXISTS movimentacoes (
            id_movimentacao INTEGER PRIMARY KEY AUTOINCREMENT,
            id_conta INTEGER NOT NULL,
            tipo TEXT NOT NULL,
            descricao TEXT,
            valor REAL NOT NULL CHECK (valor > 0),
            data TEXT NOT NULL,
            FOREIGN KEY (id_conta)
                REFERENCES contas(id_conta) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS emprestimos (
            id_emprestimo INTEGER PRIMARY KEY AUTOINCREMENT,
            id_usuario INTEGER NOT NULL,
            valor_solicitado REAL NOT NULL,
            taxa_juros REAL NOT NULL,
            quantidade_parcelas INTEGER NOT NULL,
            valor_parcela REAL NOT NULL,
            valor_total REAL NOT NULL,
            FOREIGN KEY (id_usuario)
                REFERENCES usuarios(id_usuario)
        );

        CREATE TABLE IF NOT EXISTS descontos (
            id_desconto INTEGER PRIMARY KEY AUTOINCREMENT,
            id_usuario INTEGER NOT NULL,
            descricao TEXT NOT NULL,
            valor REAL NOT NULL,
            data TEXT NOT NULL,
            status TEXT DEFAULT 'Pendente',
            FOREIGN KEY (id_usuario)
                REFERENCES usuarios(id_usuario)
        );

        CREATE TABLE IF NOT EXISTS alertas (
            id_alerta INTEGER PRIMARY KEY AUTOINCREMENT,
            id_usuario INTEGER NOT NULL,
            descricao TEXT NOT NULL,
            data TEXT NOT NULL,
            status TEXT DEFAULT 'Não visualizado',
            FOREIGN KEY (id_usuario)
                REFERENCES usuarios(id_usuario)
        );

    """)

    cursor.execute("PRAGMA table_info(usuarios)")
    colunas = {linha[1] for linha in cursor.fetchall()}
    if "beneficio" not in colunas:
        cursor.execute("ALTER TABLE usuarios ADD COLUMN beneficio REAL NOT NULL DEFAULT 0")

    conexao.commit()
    conexao.close()

    print("Tabelas criadas ou atualizadas com sucesso!")


if __name__ == "__main__":
    criar_tabelas()
