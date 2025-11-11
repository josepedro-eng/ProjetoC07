class Curso:
    def __init__(self, titulo, descricao, matricula_id, professor_id):
        self.titulo = titulo
        self.descricao = descricao
        self.matricula_id = matricula_id
        self.professor_id = professor_id

    @staticmethod
    def read_all(conn):
        cursor = conn.cursor()
        cursor.execute("""
        SELECT c.titulo, c.descricao, c.matricula_id, c.professor_id, 
               a.nome AS aluno_nome, p.nome AS professor_nome
        FROM curso c
        JOIN matricula m ON c.matricula_id = m.id
        JOIN aluno a ON m.aluno_nome = a.nome AND m.aluno_matricula_id = a.matricula_id
        JOIN professor p ON c.professor_id = p.id
        """)
        result = cursor.fetchall()
        cursor.close()
        return result
