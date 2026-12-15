import sqlite3
from datetime import datetime

banco = "diario_ia.db"


def criar_tabela():
    conexao = sqlite3.connect(banco)
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS registro_uso_ia (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            disciplina TEXT NOT NULL,
            ferramenta_ia TEXT NOT NULL,
            finalidade TEXT NOT NULL,
            data TEXT NOT NULL
        )
    """)
    conexao.commit()
    conexao.close()


def data_valida(data):
    try:
        datetime.strptime(data, "%d-%m-%Y")
        return True
    except ValueError:
        return False


def cadastrar():
    print("\n--- Novo registro ---")

    disciplina = input("Disciplina: ")
    while disciplina == "":
        print("A disciplina nao pode ficar vazia!")
        disciplina = input("Disciplina: ")

    ferramenta = input("Ferramenta de IA: ")
    while ferramenta == "":
        print("A ferramenta nao pode ficar vazia!")
        ferramenta = input("Ferramenta de IA: ")

    finalidade = input("Finalidade: ")
    while finalidade == "":
        print("A finalidade nao pode ficar vazia!")
        finalidade = input("Finalidade: ")

    data = input("Data (DD-MM-AAAA): ")
    while not data_valida(data):
        print("Data invalida! Use o formato DD-MM-AAAA.")
        data = input("Data (DD-MM-AAAA): ")

    conexao = sqlite3.connect(banco)
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO registro_uso_ia (disciplina, ferramenta_ia, finalidade, data) VALUES (?, ?, ?, ?)",
        (disciplina, ferramenta, finalidade, data)
    )
    conexao.commit()
    conexao.close()
    print("Registro cadastrado com sucesso!")


def listar():
    conexao = sqlite3.connect(banco)
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM registro_uso_ia")
    registros = cursor.fetchall()
    conexao.close()

    print("\n--- Registros de uso de IA ---")
    if len(registros) == 0:
        print("Nenhum registro cadastrado ainda.")
        return

    for registro in registros:
        print("ID:", registro[0])
        print("Disciplina:", registro[1])
        print("Ferramenta de IA:", registro[2])
        print("Finalidade:", registro[3])
        print("Data:", registro[4])
        print("------------------------")


def editar():
    listar()
    id_escolhido = input("\nDigite o ID do registro que quer editar: ")

    conexao = sqlite3.connect(banco)
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM registro_uso_ia WHERE id = ?", (id_escolhido,))
    registro = cursor.fetchone()

    if registro is None:
        print("Nao existe registro com esse ID.")
        conexao.close()
        return

    print("Deixe em branco para manter o valor atual.")

    disciplina = input("Disciplina (" + registro[1] + "): ")
    if disciplina == "":
        disciplina = registro[1]

    ferramenta = input("Ferramenta de IA (" + registro[2] + "): ")
    if ferramenta == "":
        ferramenta = registro[2]

    finalidade = input("Finalidade (" + registro[3] + "): ")
    if finalidade == "":
        finalidade = registro[3]

    data = input("Data (DD-MM-AAAA) (" + registro[4] + "): ")
    if data == "":
        data = registro[4]
    elif not data_valida(data):
        print("Data invalida! A edicao foi cancelada.")
        conexao.close()
        return

    cursor.execute(
        "UPDATE registro_uso_ia SET disciplina = ?, ferramenta_ia = ?, finalidade = ?, data = ? WHERE id = ?",
        (disciplina, ferramenta, finalidade, data, id_escolhido)
    )
    conexao.commit()
    conexao.close()
    print("Registro atualizado com sucesso!")


def excluir():
    listar()
    id_escolhido = input("\nDigite o ID do registro que quer excluir: ")

    conexao = sqlite3.connect(banco)
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM registro_uso_ia WHERE id = ?", (id_escolhido,))
    registro = cursor.fetchone()

    if registro is None:
        print("Nao existe registro com esse ID.")
        conexao.close()
        return

    confirmar = input("Tem certeza que quer excluir o registro " + id_escolhido + "? (sim/nao): ")
    if confirmar.lower() == "sim":
        cursor.execute("DELETE FROM registro_uso_ia WHERE id = ?", (id_escolhido,))
        conexao.commit()
        print("Registro excluido com sucesso!")
    else:
        print("Exclusao cancelada.")

    conexao.close()


criar_tabela()

while True:
    print("\n===== Diario de Uso de IA =====")
    print("1 - Cadastrar registro")
    print("2 - Listar registros")
    print("3 - Editar registro")
    print("4 - Excluir registro")
    print("5 - Sair")

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        editar()
    elif opcao == "4":
        excluir()
    elif opcao == "5":
        print("Ate mais!")
        break
    else:
        print("Opcao invalida, tente novamente.")