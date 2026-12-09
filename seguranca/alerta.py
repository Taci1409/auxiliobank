from database.conexao import conectar
from datetime import datetime


def registrar_alerta(usuario_id, mensagem):
    conexao = conectar()
    cursor = conexao.cursor()

    data = datetime.now().strftime("%d/%m/%Y %H:%M")

    cursor.execute("""
        INSERT INTO alertas (id_usuario, descricao, data)
        VALUES (?, ?, ?)
    """, (usuario_id, mensagem, data))

    conexao.commit()
    conexao.close()

    print("Alerta registrado com sucesso!")


def exibir_alertas(usuario_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id_alerta, descricao, data, status
        FROM alertas
        WHERE id_usuario = ?
        ORDER BY id_alerta DESC
    """, (usuario_id,))

    alertas = cursor.fetchall()

    conexao.close()

    print("\n========== MEUS ALERTAS ==========")

    if not alertas:
        print("Você não possui alertas.")

    else:
        for alerta in alertas:
            print(f"\nCódigo: {alerta[0]}")
            print(f"Mensagem: {alerta[1]}")
            print(f"Data: {alerta[2]}")
            print(f"Status: {alerta[3]}")

    print("\n==================================")


def excluir_alerta(usuario_id, alerta_id):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        DELETE FROM alertas
        WHERE id_alerta = ? AND id_usuario = ?
    """, (alerta_id, usuario_id))

    conexao.commit()

    if cursor.rowcount > 0:
        print("Alerta excluído com sucesso!")
    else:
        print("Alerta não encontrado.")

    conexao.close()
