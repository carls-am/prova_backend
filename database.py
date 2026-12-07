import sqlite3

conexao = sqlite3.connect("biblioteca.db")
conexao.execute("PRAGMA foreign_keys = ON")

def conectar_banco():
    conexao = sqlite3.connect("biblioteca.db")
    conexao.row_factory = sqlite3.Row
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao

try:
    cursor = sqlite3.connect("biblioteca.db")
    conexao.execute("""
    CREATE TABLE IF NOT EXISTS autores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        nacionalidade TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS livros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        ano INTEGER,
        autorid INTEGER NOT NULL,
        FOREIGN KEY (autorid)
            REFERENCES autores(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT UNIQUE,
        senha TEXT NOT NULL,
        perfil TEXT NOT NULL
    )
    """)

    conexao.commit()
    conexao.close()

except Exception as erro:
    conexao.rollback()
    print("Erro ao conectar com o banco de dados", erro)

finally:
    conexao.close()