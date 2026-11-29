
import sqlite3

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE usuarios (
        id INTEGER PRIMARY KEY,
        usuario TEXT,
        senha TEXT
    )
""")

cursor.execute("""
    INSERT INTO usuarios (usuario, senha)
    VALUES ('admin', 'senha123'),
           ('usuario', 'teste456')
""")

conn.commit()

usuario = input("Usuario: ")
senha = input("Senha: ")

# VULNERABILIDADE: entrada concatenada diretamente na SQL
query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"

print("SQL executado:", query)

cursor.execute(query)
resultado = cursor.fetchone()

if resultado:
    print("Acesso autorizado!")
else:
    print("Credenciais invalidas!")

conn.close()
