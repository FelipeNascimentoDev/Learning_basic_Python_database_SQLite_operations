import sqlite3
from pathlib import Path

ROOT_PATH = Path(__file__).parent

conexao = sqlite3.connect(ROOT_PATH / "meu_banco.db")
cursor = conexao.cursor()
cursor.row_factory = sqlite3.Row    # Permite transformar retornos em 'Dict' ao invés de 'Tuple'


try:
    cursor.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", ('Teste 1', 'teste1@email.com'))
    cursor.execute("INSERT INTO clientes (id, nome, email) VALUES (?, ?, ?)", (3, 'Teste 2', 'teste2@email.com'))
    conexao.commit()
except Exception as exc:
    print(f"Ops! Um erro correu: {exc}")
    conexao.rollback()
