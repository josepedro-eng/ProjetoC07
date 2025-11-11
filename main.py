from database.connection import get_connection
from models.professor import Professor
from models.aluno import Aluno
from models.cliente import Cliente
from models.pedido import Pedido
import time
import os

class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def titulo(texto):
    print(f"\n{Colors.HEADER}{'=' * 60}")
    print(f"{Colors.BOLD}{texto.center(60)}{Colors.ENDC}")
    print(f"{Colors.HEADER}{'=' * 60}{Colors.ENDC}\n")

def main():
    limpar_tela()
    titulo("APRENDIZADO AO NÍVEL MAXÍMO, SUA PLATAFORMA DE COMPRA DE CURSOS")

    print(f"{Colors.OKCYAN}Conectando ao banco de dados...{Colors.ENDC}")
    connection = get_connection()
    time.sleep(1)

    if not connection:
        print(f"{Colors.FAIL}Falha na conexão. Verifique o banco de dados!{Colors.ENDC}")
        return

    print(f"{Colors.OKGREEN}Conexão estabelecida com sucesso!{Colors.ENDC}\n")
    time.sleep(0.5)

    # === PROFESSORES ===
    titulo("📘 PROFESSORES")
    professores = Professor.read_all(connection)
    if professores:
        for p in professores:
            print(f"{Colors.OKBLUE}ID:{Colors.ENDC} {p.id} | {Colors.BOLD}{p.nome}{Colors.ENDC} | {p.email}")
    else:
        print(f"{Colors.WARNING}Nenhum professor encontrado.{Colors.ENDC}")

    # === ALUNOS ===
    titulo("🎓 ALUNOS")
    alunos = Aluno.read_all(connection)
    if alunos:
        for a in alunos:
            print(f"{Colors.OKCYAN}{a.nome}{Colors.ENDC} | {a.email} | Idade: {a.idade} | Matrícula: {a.matricula_id}")
    else:
        print(f"{Colors.WARNING}Nenhum aluno cadastrado.{Colors.ENDC}")

    # === CURSOS ===
    titulo("💻 CURSOS")
    cursor = connection.cursor()
    cursor.execute("""
        SELECT c.titulo, p.nome AS professor_nome
        FROM curso c
        LEFT JOIN professor p ON c.professor_id = p.id
        ORDER BY c.titulo
    """)
    cursos = cursor.fetchall()
    if cursos:
        for titulo_curso, professor_nome in cursos:
            print(f"{Colors.OKGREEN}• {titulo_curso}{Colors.ENDC} "
                  f"{Colors.OKCYAN}(Professor: {professor_nome if professor_nome else 'Não atribuído'}){Colors.ENDC}")
    else:
        print(f"{Colors.WARNING}Nenhum curso encontrado.{Colors.ENDC}")
    cursor.close()

    # === NOVOS ALUNOS ===
    titulo("🧾 NOVOS ALUNOS")
    clientes = Cliente.read_all(connection)
    if clientes:
        for c in clientes:
            print(f"{Colors.BOLD}{c.id}. {c.nome}{Colors.ENDC} | {c.email}")
    else:
        print(f"{Colors.WARNING}Nenhum cliente encontrado.{Colors.ENDC}")

    # === PEDIDOS ===
    titulo("💰 PEDIDOS")
    pedidos = Pedido.read_all(connection)
    if pedidos:
        cursor = connection.cursor()
        for p in pedidos:
            pedido_id, cliente_nome, data_pedido, valor_total = p

            print(f"{Colors.BOLD}Pedido #{pedido_id}{Colors.ENDC}")
            print(f"👤 Cliente: {Colors.OKBLUE}{cliente_nome}{Colors.ENDC}")
            print(f"📅 Data: {Colors.OKCYAN}{data_pedido}{Colors.ENDC}")
            print(f"💵 Total: {Colors.OKGREEN}R${valor_total:.2f}{Colors.ENDC}")

            cursor.execute("""
                SELECT pr.nome, ip.quantidade, ip.subtotal
                FROM itens_pedido ip
                JOIN produtos pr ON ip.produto_id = pr.id
                WHERE ip.pedido_id = %s
            """, (pedido_id,))
            itens = cursor.fetchall()

            if itens:
                print(f"{Colors.BOLD}🛒 Itens comprados:{Colors.ENDC}")
                for nome_produto, quantidade, subtotal in itens:
                    print(f"   → {Colors.OKCYAN}{nome_produto}{Colors.ENDC} "
                          f"(Qtd: {quantidade}, Subtotal: R${subtotal:.2f})")
            else:
                print(f"   {Colors.WARNING}Nenhum item neste pedido.{Colors.ENDC}")
            print(f"{Colors.HEADER}{'-' * 60}{Colors.ENDC}")
        cursor.close()
    else:
        print(f"{Colors.WARNING}Nenhum pedido registrado.{Colors.ENDC}")

    print(f"\n{Colors.HEADER}{'='*60}{Colors.ENDC}")
    print(f"{Colors.BOLD}Encerrando conexão...{Colors.ENDC}")
    time.sleep(0.8)
    connection.close()
    print(f"{Colors.OKGREEN}Conexão encerrada com sucesso!{Colors.ENDC}\n")

if __name__ == "__main__":
    main()