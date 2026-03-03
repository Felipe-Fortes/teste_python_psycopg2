import pg8000.native
import os

hostname = os.getenv('DB_HOST', 'localhost')
database = 'usuarios'
username = 'postgres'
password = 'admin'
port_id = 5432

try:
    connection = pg8000.native.Connection(
        host=hostname,
        database=database,
        user=username,
        password=password,
        port=port_id
    )
    print("Conexão bem-sucedida!")
    add = connection.run("INSERT INTO clientes (id, primeiro_nome, ultimo_nome) VALUES (5, 'Kleber', 'Silva')")
    rows = connection.run("SELECT * FROM clientes")
    print(rows)
    connection.close()
except Exception as error:
    print(f"Erro ao conectar ao banco de dados: {error}")