import sqlite3

# Conexão com o DB ou criar um novo DB
def connect():
    conn = sqlite3.connect("data.db")
    return conn

# Função para --->INSERIR<--- um novo Livro
def insert_book(titulo, autor, editora, ano_publicacao, isbn, categoria, descricao):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO livros (titulo, autor, editora, ano_publicacao, isbn, categoria, descricao)\
                    VALUES (?, ?, ?, ?, ?, ?, ?)", (titulo, autor, editora, ano_publicacao, isbn, categoria, descricao))
    conn.commit()
    conn.close()

# Função para --->INSERIR<--- um novo Usuário
def insert_user(nome, sobrenome, matricula, email, telefone):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usuarios (nome, sobrenome, matricula, email, telefone)\
                    VALUES (?, ?, ?, ?, ?)", (nome, sobrenome, matricula, email, telefone))
    conn.commit()
    conn.close()

# Função para --->EXIBIR<-- todos os Livros
def show_books():
    conn = connect()
    livros = conn.execute("SELECT * FROM livros").fetchall()
    conn.close()
    if not livros:
        print("Nenhum livro encontrado na biblioteca.")
        return []  # Retorna uma lista vazia para evitar problemas de iteração
    print("Livros na biblioteca:")
    for livro in livros:
        print(
            f"ID: {livro[0]}\nTitulo: {livro[1]}\nAutor: {livro[2]}\nEditora: {livro[3]}\nAno de publicacao: {livro[4]}\nISBN: {livro[5]}")
    return livros  # Retorna a lista de livros para que a interface possa usá-la

# Exemplo das funções
# insert_book("O Senhor dos Aneis", "J. R. R. Tolkien", "Editora A", 1954, "978-3-16-148410-0")
# insert_user("Joaquim", "Silva", "Rua das Flores, 123", "vY5n0@example.com", "123-456-7890")
# Está comentado pelo fato depois que criar as conexões vamos inserir essas
# informações nas tabelas
# show_books()

# Função para --->REALIZAR<--- emprestimos de Livros
def insert_loan(id_usuario, id_livro, data_emprestimo, data_devolucao):

    conn = connect()
    cursor = conn.cursor()

    # verifica se o livro existe
    cursor.execute(
        "SELECT id FROM livros WHERE id = ?",
        (id_livro,)
    )

    livro = cursor.fetchone()

    if not livro:
        conn.close()
        raise Exception("Livro não encontrado.")

    # verifica se usuário existe
    cursor.execute(
        "SELECT id FROM usuarios WHERE id = ?",
        (id_usuario,)
    )

    usuario = cursor.fetchone()

    if not usuario:
        conn.close()
        raise Exception("Usuário não encontrado.")

    # verifica se já está emprestado
    cursor.execute(
        """
        SELECT id
        FROM emprestimos
        WHERE id_livro = ?
        AND data_devolucao IS NULL
        """,
        (id_livro,)
    )

    emprestimo_aberto = cursor.fetchone()

    if emprestimo_aberto:
        conn.close()
        raise Exception("Este livro já está emprestado.")

    cursor.execute(
        """
        INSERT INTO emprestimos
        (id_livro, id_usuario, data_emprestimo, data_devolucao)
        VALUES (?, ?, ?, ?)
        """,
        (
            id_livro,
            id_usuario,
            data_emprestimo,
            data_devolucao
        )
    )

    conn.commit()
    conn.close()

# Função para exibir todos os livros emprestados no momento
def get_books_on_loan():
    conn = connect()
    result = conn.execute("SELECT livros.titulo, usuarios.nome, emprestimos.id, usuarios.sobrenome, emprestimos.data_emprestimo, emprestimos.data_devolucao "
                          "FROM livros "
                          "INNER JOIN emprestimos ON livros.id = emprestimos.id_livro "
                          "INNER JOIN usuarios ON emprestimos.id_usuario = usuarios.id "
                          "ORDER BY emprestimos.id DESC").fetchall()
    conn.close()
    return result

# #Exemplo das funções
# insert_book("O Senhor dos Aneis", "J. R. R. Tolkien", "Editora A", 1954, "978-3-16-148410-0")
# insert_user("Joaquim", "Silva", "Rua das Flores, 123", "vY5n0@example.com", "123-456-7890")
# insert_loan(1, 1, "2022-01-01", "None")
# print(get_books_on_loan())

# Função para --->EXIBIR<-- todos os Usuários
def get_user():
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT * FROM usuarios")
    users = c.fetchall()
    conn.close()
    return users

# Função para devolução de um emprestimo
def return_loan(id_emprestimo, data_devolucao):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id
        FROM emprestimos
        WHERE id = ?
        AND data_devolucao IS NULL
        """,
        (id_emprestimo,)
    )

    emprestimo = cursor.fetchone()

    if not emprestimo:
        conn.close()
        raise Exception(
            "Empréstimo não encontrado ou já devolvido."
        )

    cursor.execute(
        """
        UPDATE emprestimos
        SET data_devolucao = ?
        WHERE id = ?
        """,
        (data_devolucao, id_emprestimo)
    )

    conn.commit()
    conn.close()