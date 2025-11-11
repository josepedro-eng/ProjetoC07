class Pedido:
    def __init__(self, id, cliente_id, data_pedido, valor_total):
        self.id = id
        self.cliente_id = cliente_id
        self.data_pedido = data_pedido
        self.valor_total = valor_total

    @staticmethod
    def read_all(conn):
        cursor = conn.cursor()
        cursor.execute("""
        SELECT p.id, c.nome, p.data_pedido, p.valor_total
        FROM pedidos p
        JOIN clientes c ON p.cliente_id = c.id
        """)
        result = cursor.fetchall()
        cursor.close()
        return result
