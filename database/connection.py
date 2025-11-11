import mysql.connector
from mysql.connector import Error

HOST = 'localhost'
USER = 'root'
PASSWORD = 'Root' 
DATABASE = 'ProjetoCO7'

def get_connection():
    try:
        connection = mysql.connector.connect(
            host=HOST,
            user=USER,
            password=PASSWORD,
            database=DATABASE
        )
        if connection.is_connected():
            print(f" Conectado com sucesso ao banco de dados '{DATABASE}'!")
            return connection

    except Error as e:
        print(f" Erro ao conectar ao banco de dados: {e}")
        return None


# Teste da conexão
if __name__ == "__main__":
    conn = get_connection()
    if conn:
        conn.close()
        print(" Conexão encerrada.")
