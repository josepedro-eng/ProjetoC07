class Aluno:
    def __init__(self, nome, email, idade, matricula_id):
        self.nome = nome
        self.email = email
        self.idade = idade
        self.matricula_id = matricula_id

    @staticmethod
    def read_all(conn):
        cursor = conn.cursor()
        cursor.execute("SELECT nome, email, idade, matricula_id FROM aluno")
        result = [Aluno(*row) for row in cursor.fetchall()]
        cursor.close()
        return result
