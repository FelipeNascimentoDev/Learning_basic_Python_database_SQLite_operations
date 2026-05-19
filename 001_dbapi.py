import sqlite3
from pathlib import Path

ROOT_PATH = Path(__file__).parent

conexao = sqlite3.connect(ROOT_PATH / "meu_banco.db")
cursor = conexao.cursor()
cursor.row_factory = sqlite3.Row    # Permite transformar retornos em 'Dict' ao invés de 'Tuple'



def criar_tabela(conexao, cursor):
    cursor.execute('CREATE TABLE clientes (' \
        'id INTEGER PRIMARY KEY AUTOINCREMENT,' \
        'nome VARCHAR(100),' \
        'email VARCHAR(100)' \
    ')')
    conexao.commit()    # Fazer 'commit' para efetivar alterações / deleções / inserções


def inserir_registros(conexao, cursor, nome, email):
    data = (nome, email)
    cursor.execute('INSERT INTO clientes (nome, email) VALUES (?,?);', data)    # Jeito mais seguro de passar os dados
    conexao.commit()    # Fazer 'commit' para efetivar alterações / deleções / inserções


def atualizar_registro(conexao, cursor, nome, email, id):
    data = (nome, email, id)
    cursor.execute('UPDATE clientes SET nome=?,' \
                   'email=? WHERE id=?;', data)
    conexao.commit()    # Fazer 'commit' para efetivar alterações / deleções / inserções


def deletar_registro(conexao, cursor, id):
    data = (id, )
    cursor.execute('DELETE FROM clientes WHERE id=?;', data)
    conexao.commit()    # Fazer 'commit' para efetivar alterações / deleções / inserções



def inserir_varios_registros(conexao, cursor, dados):
    cursor.executemany("INSERT INTO clientes (nome, email) VALUES (?,?);", dados)
    conexao.commit()
    

# dados = [                             # Usar com o método 'inserir_varios_registros'
#     ('Lucas', 'lucas@email.com'),
#     ('Mariana', 'mariana@email.com'),
#     ('José', 'jose@email.com'),
    
# ]



def recuperar_cliente(cursor, id):
    cursor.execute('SELECT * FROM clientes WHERE id=?;',(id, ))
    return cursor.fetchone()    # Se não houver 'match' retorna 'None'


def listar_clientes(cursor):
    cursor.execute('SELECT * FROM clientes')
    return cursor.fetchall()    # Usar 'fetchall' para retornar todos


clientes = listar_clientes(cursor)
for cliente in clientes:
    print(dict(cliente))


cliente = recuperar_cliente(cursor, 3)
print(dict(cliente))
print("\n")
print(cliente["id"], cliente["nome"], cliente["email"])

