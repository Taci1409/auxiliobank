import sqlite3

def conectar():
    conexao = sqlite3.connect("auxiliobank.db")
    return conexao
