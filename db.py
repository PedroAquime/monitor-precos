import sqlite3
from datetime import datetime


def conectar():
    conexao = sqlite3.connect("precos.db")
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS historico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            preco REAL,
            disponivel INTEGER,
            url TEXT,
            coletado_em TEXT
        )
    """)
    return conexao


def salvar_produto(conexao, produto):
    conexao.execute(
        "INSERT INTO historico (nome, preco, disponivel, url, coletado_em) VALUES (?, ?, ?, ?, ?)",
        (
            produto["nome"],
            produto["preco"],
            1 if produto["disponivel"] else 0,
            produto["url"],
            datetime.now().isoformat(timespec="seconds"),
        ),
    )
    conexao.commit()

def ultimo_preco(conexao, url):
    cursor = conexao.execute(
        "SELECT preco FROM historico WHERE url = ? ORDER BY id DESC LIMIT 1",
        (url,),)
    linha = cursor.fetchone()
    return linha[0] if linha else None