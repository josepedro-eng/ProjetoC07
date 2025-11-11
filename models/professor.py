class Professor:
    def __init__(self, id, nome, email):
        self.id = id
        self.nome = nome
        self.email = email

    @staticmethod
    def read_all(conn):
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, email FROM professor")
        result = [Professor(*row) for row in cursor.fetchall()]
        cursor.close()
        return result
