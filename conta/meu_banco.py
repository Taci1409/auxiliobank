"""MEU BANCO: regras da conta bancária (conta/meu_banco.py).

Tudo é lido/gravado no auxiliobank.db (via database.conexao.conectar):
  usuarios       -> quem é o titular
  contas         -> saldo de cada usuário
  movimentacoes  -> histórico de depósitos e saques da conta
"""
import sys
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

# permite rodar `python conta/saldo.py` direto, sem configurar o PYTHONPATH
sys.path.append(str(Path(__file__).resolve().parent.parent))

from database.conexao import conectar  # noqa: E402

SALDO_INICIAL = 0.0


# ---------------------------------------------------------------- utilidades
def formatar(valor):
    """1500.5 -> 'R$ 1.500,50'"""
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def ler_valor(mensagem):
    """Pede um valor em reais. Retorna float (2 casas) ou None se inválido."""
    texto = input(mensagem).strip().replace(",", ".")
    try:
        valor = Decimal(texto)
    except InvalidOperation:
        print("Digite um número válido.")
        return None
    if not valor.is_finite():
        print("Digite um número válido.")
        return None
    if valor != valor.quantize(Decimal("0.01")):
        print("Use até duas casas decimais.")
        return None
    return float(valor)


def _agora():
    return datetime.now().strftime("%d/%m/%Y %H:%M")


# --------------------------------------------------------------- identificação
def identificar_usuario():
    """Pede CPF/e-mail e senha (mesma regra do login.py).
    Retorna o id_usuario ou None se os dados estiverem errados."""
    print("\n======= MEU BANCO: IDENTIFICAÇÃO =======")
    usuario = input("Insira seu CPF ou e-mail: ").strip()
    senha = input("Digite sua senha: ")
    cpf_limpo = usuario.replace(".", "").replace("-", "").replace(" ", "")

    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(
            """SELECT id_usuario FROM usuarios
               WHERE (cpf = ? OR cpf = ? OR email = ?) AND senha = ?""",
            (usuario, cpf_limpo, usuario, senha),
        )
        linha = cursor.fetchone()
    finally:
        conexao.close()

    if linha is None:
        print("\nCPF, e-mail ou senha incorretos!")
        return None
    return linha[0]


def executar_como_usuario(menu):
    """Identifica o usuário e abre o menu informado para ele."""
    id_usuario = identificar_usuario()
    if id_usuario is not None:
        menu(id_usuario)


def obter_nome(id_usuario):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT nome FROM usuarios WHERE id_usuario = ?", (id_usuario,))
        linha = cursor.fetchone()
        return linha[0] if linha else "Usuário"
    finally:
        conexao.close()


# ---------------------------------------------------------------------- conta
def obter_conta(id_usuario):
    """Retorna o id_conta do usuário, criando a conta se ainda não existir
    (o cadastro não cria conta, então ela nasce no primeiro uso)."""
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT id_conta FROM contas WHERE id_usuario = ?", (id_usuario,))
        linha = cursor.fetchone()
        if linha:
            return linha[0]
        cursor.execute(
            "INSERT INTO contas (id_usuario, saldo) VALUES (?, ?)",
            (id_usuario, SALDO_INICIAL),
        )
        conexao.commit()
        return cursor.lastrowid
    finally:
        conexao.close()


def consultar_saldo(id_usuario):
    id_conta = obter_conta(id_usuario)
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT saldo FROM contas WHERE id_conta = ?", (id_conta,))
        return cursor.fetchone()[0]
    finally:
        conexao.close()


def _movimentar(id_usuario, tipo, valor):
    """Atualiza o saldo e grava a movimentação na mesma transação."""
    id_conta = obter_conta(id_usuario)
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        if tipo == "Depósito":
            cursor.execute(
                "UPDATE contas SET saldo = ROUND(saldo + ?, 2) WHERE id_conta = ?",
                (valor, id_conta),
            )
        else:
            # só debita se houver saldo suficiente (checagem atômica)
            cursor.execute(
                """UPDATE contas SET saldo = ROUND(saldo - ?, 2)
                   WHERE id_conta = ? AND saldo >= ?""",
                (valor, id_conta, valor),
            )
            if cursor.rowcount == 0:
                conexao.rollback()
                return False, "Saldo insuficiente para realizar o saque."

        cursor.execute(
            """INSERT INTO movimentacoes (id_conta, tipo, descricao, valor, data)
               VALUES (?, ?, ?, ?, ?)""",
            (id_conta, tipo, f"{tipo} em conta", valor, _agora()),
        )
        conexao.commit()
        return True, f"{tipo} de {formatar(valor)} realizado com sucesso."
    except Exception:
        conexao.rollback()
        raise
    finally:
        conexao.close()


def depositar(id_usuario, valor):
    """Retorna (sucesso, mensagem)."""
    if valor <= 0:
        return False, "Valor inválido. O depósito deve ser maior que zero."
    return _movimentar(id_usuario, "Depósito", valor)


def sacar(id_usuario, valor):
    """Retorna (sucesso, mensagem)."""
    if valor <= 0:
        return False, "Valor inválido. O saque deve ser maior que zero."
    return _movimentar(id_usuario, "Saque", valor)


def listar_movimentacoes(id_usuario, filtro=None):
    """Lista de dicts {tipo, valor, data}, da mais antiga para a mais nova."""
    id_conta = obter_conta(id_usuario)
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        sql = "SELECT tipo, valor, data FROM movimentacoes WHERE id_conta = ?"
        params = [id_conta]
        if filtro:
            sql += " AND tipo = ?"
            params.append(filtro)
        sql += " ORDER BY id_movimentacao"
        cursor.execute(sql, params)
        return [{"tipo": t, "valor": v, "data": d} for t, v, d in cursor.fetchall()]
    finally:
        conexao.close()


def totais(id_usuario):
    """Retorna (entradas, saídas) do usuário."""
    entradas = saidas = 0.0
    for m in listar_movimentacoes(id_usuario):
        if m["tipo"] == "Depósito":
            entradas += m["valor"]
        else:
            saidas += m["valor"]
    return round(entradas, 2), round(saidas, 2)


def obter_beneficio(id_usuario):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT beneficio FROM usuarios WHERE id_usuario = ?", (id_usuario,))
        linha = cursor.fetchone()
        return float(linha[0]) if linha and linha[0] is not None else 0.0
    finally:
        conexao.close()