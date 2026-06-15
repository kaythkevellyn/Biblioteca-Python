from tkinter import *
from tkinter import Tk, ttk
from tkinter import messagebox
from datetime import datetime
# importando as funções da VIEW.PY
from view import *
from pathlib import Path
from PIL import Image, ImageTk
from recomendacao import recomendar_livros

BASE_DIR = Path(__file__).resolve().parent.parent
IMG_DIR = BASE_DIR / "Imagens"

# Paleta de cores moderna
co0 = "#111827"
co1 = "#ffffff"
co2 = "#2563eb"
co3 = "#1e40af"
co4 = "#0f172a"
co5 = "#22c55e"
co6 = "#1e293b"
co7 = "#38bdf8"
co8 = "#334155"
co9 = "#cbd5e1"
co10 = "#94a3b8"
co11 = "#f8fafc"

# Criando a janela principal
window = Tk()
window.title("Sistema de Gerenciamento de Livros")
window.state('zoomed')
window.configure(bg=co11)
window.minsize(1200, 700)

window.grid_columnconfigure(0, weight=0, minsize=260)
window.grid_columnconfigure(1, weight=1)
window.grid_rowconfigure(1, weight=1)

style = ttk.Style(window)
style.theme_use("clam")

style.configure("Sidebar.TButton", font=("Segoe UI", 11, "bold"), padding=12, background=co4, foreground=co1, borderwidth=0, anchor="w")
style.map("Sidebar.TButton", background=[('active', co2)], foreground=[('active', co1)])

style.configure("Card.TFrame", background=co1)
# Frame -----------------------------------------------

frameUP = Frame(window,bg=co4, height=60)
frameUP.grid(row=0, column=0, columnspan=2, sticky=NSEW)

frameLeft = Frame(window,bg=co0)
frameLeft.grid(row=1, column=0, sticky=NSEW)

frameRight = Frame(window, bg=co11)
frameRight.grid(row=1, column=1, sticky="nsew")

frameRight.grid_rowconfigure(0, weight=1)
frameRight.grid_columnconfigure(0, weight=1)

window.grid_rowconfigure(1, weight=1)
window.grid_columnconfigure(1, weight=1)

# Logo -----------------------------------------------
# Abrindo Imagem Título no Cabeçalho
app_img = Image.open(IMG_DIR / "logo.png")
app_img = app_img.resize(((40, 40)))
app_img = ImageTk.PhotoImage(app_img)

app_logo = Label(frameUP, image=app_img, compound=LEFT, padx=5, anchor=NW, bg=co6, fg=co1)
app_logo.place(x=5, y=0)

app_ = Label(frameUP, text="Sistema de Gerenciamento de Livros", compound=LEFT, padx=5, anchor=NW,
             font=('Segoe UI', 18, 'bold'), bg=co6, fg=co1)
app_.place(x=50, y=7)

# Linha de borda do cabeçalho
app_line = Frame(frameUP, height=2, bg=co2)
app_line.pack(side=BOTTOM, fill=X)

# Menu -----------------------------------------------

# Novo Usuário
img_user = Image.open(IMG_DIR / "user.png")
img_user = img_user.resize((18, 18))
img_user = ImageTk.PhotoImage(img_user)
b_user = Button(frameLeft, image=img_user, text="Novo Usuário", command=lambda: control('novo usuario'), compound=LEFT,
                anchor=NW, font=('Segoe UI', 11, 'bold'), overrelief=RIDGE, relief=FLAT, bg=co0, fg=co1, activebackground=co2, activeforeground=co1, bd=0, cursor="hand2")
b_user.grid(row=0, column=0, sticky=NSEW, padx=5, pady=6)

# Ver Usuário ------------------------------------------
img_see_user = Image.open(IMG_DIR / "user.png")
img_see_user = img_see_user.resize((18, 18))
img_see_user = ImageTk.PhotoImage(img_see_user)
b_see_user = Button(frameLeft, image=img_see_user, command=lambda: control('ver usuarios'),
                    text="Exibir todos os Usuários", compound=LEFT, anchor=NW, font=('Segoe UI', 11, 'bold'), overrelief=RIDGE,
                    relief=FLAT, bg=co0, fg=co1, activebackground=co2, activeforeground=co1, bd=0, cursor="hand2")
b_see_user.grid(row=2, column=0, sticky=NSEW, padx=5, pady=6)

# Novo Livro ------------------------------------------
img_book = Image.open(IMG_DIR / "book.png")
img_book = img_book.resize((18, 18))
img_book = ImageTk.PhotoImage(img_book)
b_book = Button(frameLeft, image=img_book, text="Novo Livro", command=lambda: control('novo livro'), compound=LEFT,
                anchor=NW, font=('Segoe UI', 11, 'bold'), overrelief=RIDGE, relief=FLAT, bg=co0, fg=co1, activebackground=co2, activeforeground=co1, bd=0, cursor="hand2")
b_book.grid(row=1, column=0, sticky=NSEW, padx=5, pady=6)

# Ver Livro ------------------------------------------
img_see_book = Image.open(IMG_DIR / "book.png")
img_see_book = img_see_book.resize((18, 18))
img_see_book = ImageTk.PhotoImage(img_see_book)
b_see_book = Button(frameLeft, image=img_see_book, command=lambda: control('ver livros'), text="Exibir todos os Livros",
                    compound=LEFT, anchor=NW, font=('Segoe UI', 11, 'bold'), overrelief=RIDGE, relief=FLAT, bg=co0, fg=co1, activebackground=co2, activeforeground=co1, bd=0, cursor="hand2")
b_see_book.grid(row=3, column=0, sticky=NSEW, padx=5, pady=6)

# Realizar um Emprestimo ----------------------------
img_loan = Image.open(IMG_DIR / "add.png")
img_loan = img_loan.resize((18, 18))
img_loan = ImageTk.PhotoImage(img_loan)
b_loan = Button(frameLeft, image=img_loan, text="Realizar um Emprestimo", command=lambda: control('emprestimo'),
                compound=LEFT, anchor=NW, font=('Segoe UI', 11, 'bold'), overrelief=RIDGE, relief=FLAT, bg=co0, fg=co1, activebackground=co2, activeforeground=co1, bd=0, cursor="hand2")
b_loan.grid(row=4, column=0, sticky=NSEW, padx=5, pady=6)

# Devolução de Empréstimo ----------------------------
img_devolution = Image.open(IMG_DIR / "add.png")
img_devolution = img_devolution.resize((18, 18))
img_devolution = ImageTk.PhotoImage(img_devolution)
b_devolution = Button(frameLeft, image=img_devolution, text="Devolução de Empréstimo",
                      command=lambda: control('devolucao'), compound=LEFT, anchor=NW, font=('Segoe UI', 11, 'bold'), overrelief=RIDGE,
                      relief=FLAT, bg=co0, fg=co1, activebackground=co2, activeforeground=co1, bd=0, cursor="hand2")
b_devolution.grid(row=5, column=0, sticky=NSEW, padx=5, pady=6)

# Livros emprestados no momento ----------------------
img_books_on_loan = Image.open(IMG_DIR / "add.png")
img_books_on_loan = img_books_on_loan.resize((18, 18))
img_books_on_loan = ImageTk.PhotoImage(img_books_on_loan)
b_books_on_loan = Button(frameLeft, image=img_books_on_loan, text="Histórico de Emprestimos",
                         command=lambda: control('livros emprestados'), compound=LEFT, anchor=NW, font=('Segoe UI', 11, 'bold'),
                         overrelief=RIDGE, relief=FLAT, bg=co0, fg=co1, activebackground=co2, activeforeground=co1, bd=0, cursor="hand2")
b_books_on_loan.grid(row=6, column=0, sticky=NSEW, padx=5, pady=6)

# Recomendação de livros -----------------------------
b_recommend = Button(frameLeft, text="Recomendações", command=lambda: control('recomendacao'), compound=LEFT, anchor=NW,
                     font=('Segoe UI', 11, 'bold'), overrelief=RIDGE, relief=FLAT, bg=co0, fg=co1, activebackground=co2, activeforeground=co1, bd=0, cursor="hand2")
b_recommend.grid(row=7, column=0, sticky=NSEW, padx=5, pady=6)

# Função para controlar o MENU -----------------------
def control(i):
    # Novo usuário
    if i == 'novo usuario':
        for widget in frameRight.winfo_children():
            widget.destroy()
        # chamando a função novo usuário
        novo_usuario()

    # Novo Livro
    if i == 'novo livro':
        for widget in frameRight.winfo_children():
            widget.destroy()
        # chamando a função novo livro
        novo_livro()

    # Ver Usuários
    if i == 'ver usuarios':
        for widget in frameRight.winfo_children():
            widget.destroy()
        # chamando a função ver usuários
        ver_usuarios()

    # Ver Livros
    if i == 'ver livros':
        for widget in frameRight.winfo_children():
            widget.destroy()
        # chamando a função ver livros
        ver_livros()

    # Realizar um Emprestimo
    if i == 'emprestimo':
        for widget in frameRight.winfo_children():
            widget.destroy()
        # chamando a função realizar um emprestimo
        emprestimo()

    # Devolução de Empréstimo
    if i == 'devolucao':
        for widget in frameRight.winfo_children():
            widget.destroy()
        # chamando a função realizar um emprestimo
        devolucao()

    # Livros emprestados no momento
    if i == 'livros emprestados':
        for widget in frameRight.winfo_children():
            widget.destroy()
        # chamando a função realizar um emprestimo
        exibir_livros()

    if i == 'recomendacao':
        for widget in frameRight.winfo_children():
            widget.destroy()
        tela_recomendacao()


# Linha de borda do cabeçalho ------------------------
app_line = Frame(frameUP, height=2, bg=co2)
app_line.pack(side=BOTTOM, fill=X)


# Função para -->INSERIR<-- um novo Usuário
def novo_usuario():

    global img_save

    for widget in frameRight.winfo_children():
        widget.destroy()

    def add_user():
        first_name = e_f_name.get()
        last_name = e_l_name.get()
        registration = e_registration.get()
        email = e_email.get()
        phone = e_phone.get()

        lista = [first_name, last_name, registration, email, phone]

        for item in lista:
            if item == '':
                messagebox.showerror("Erro", "Preencha todos os campos!")
                return

        insert_user(first_name, last_name, registration, email, phone)

        messagebox.showinfo("Sucesso", f"Usuário '{first_name} {last_name}' cadastrado!")

    # CARD PRINCIPAL
    card = Frame(frameRight, bg=co1, bd=1, relief="solid")
    card.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)

    # RESPONSIVIDADE
    frameRight.grid_rowconfigure(0, weight=1)
    frameRight.grid_columnconfigure(0, weight=1)

    card.grid_columnconfigure(0, weight=1)
    card.grid_columnconfigure(1, weight=4)

    card.grid_rowconfigure(999, weight=1)

    # TOPO
    top = Frame(card, bg=co1)
    top.grid(row=0, column=0, columnspan=2, sticky="ew", padx=35, pady=(30, 20))
    top.grid_columnconfigure(1, weight=1)

    icon = Label(top, text="👤", font=("Segoe UI Emoji", 30), bg=co1, fg=co2)
    icon.grid(row=0, column=0, padx=(0, 15))

    titulo = Label(top, text="Inserir Novo Usuário", font=("Segoe UI", 24, "bold"), bg=co1, fg=co4)
    titulo.grid(row=0, column=1, sticky="w")

    linha = Frame(card, bg=co2, height=3)
    linha.grid(row=1, column=0, columnspan=2, sticky="ew", padx=35, pady=(0, 30))

    # CAMPOS
    labels = ["Primeiro Nome", "Sobrenome", "Matrícula", "E-mail", "Telefone"]

    entries = []

    for i, texto in enumerate(labels):
        lbl = Label(card, text=texto, font=("Segoe UI", 13), bg=co1, fg=co4)
        lbl.grid(row=i + 2, column=0, sticky="w", padx=(35, 10), pady=15)

        entry = Entry(card, font=("Segoe UI", 13), relief="solid", bd=1)
        entry.grid(row=i + 2, column=1, sticky="nsew", padx=(0, 35), pady=15, ipady=12)

        entries.append(entry)

    e_f_name = entries[0]
    e_l_name = entries[1]
    e_registration = entries[2]
    e_email = entries[3]
    e_phone = entries[4]

    # BOTÃO
    bottom = Frame(card, bg=co1)
    bottom.grid(row=998, column=0, columnspan=2, sticky="ew", padx=35, pady=30)

    img_save = Image.open(IMG_DIR / "save.png")
    img_save = img_save.resize((20, 20))
    img_save = ImageTk.PhotoImage(img_save)

    b_save = Button(bottom, image=img_save, compound=LEFT, command=add_user, text="  Salvar Usuário", bg=co2, fg=co1, activebackground=co3, activeforeground=co1, relief=FLAT, cursor="hand2", padx=30, pady=14, font=("Segoe UI", 12, "bold"))
    b_save.pack(anchor="w")


# Função para -->VER<-- Usuários
def ver_usuarios():

    for widget in frameRight.winfo_children():
        widget.destroy()

    # Card principal
    card = Frame(frameRight, bg=co1, bd=1, relief="solid", padx=25, pady=20)
    card.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

    frameRight.grid_rowconfigure(0, weight=1)
    frameRight.grid_columnconfigure(0, weight=1)

    # Cabeçalho
    icon_label = Label(card, text="👥", font=('Segoe UI Emoji', 28), bg=co1, fg=co2)
    icon_label.grid(row=0, column=0, padx=(0, 15), sticky="w")

    titulo = Label(card, text="Usuários Cadastrados", font=('Segoe UI', 24, 'bold'), bg=co1, fg=co4)
    titulo.grid(row=0, column=1, sticky="w")

    linha = Frame(card, height=3, bg=co2)
    linha.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(10, 20))

    dados = get_user()

    if not dados:
        Label(card, text="Nenhum usuário cadastrado.", font=('Segoe UI', 12), bg=co1, fg=co8).grid(row=2, column=0, columnspan=2, pady=30)
        return

    # Área da tabela
    tabela_frame = Frame(card, bg=co1)
    tabela_frame.grid(row=2, column=0, columnspan=2, sticky="nsew")

    card.grid_rowconfigure(2, weight=1)
    card.grid_columnconfigure(1, weight=1)

    list_header = ['ID', 'Nome', 'Sobrenome', 'Matricula', 'Email', 'Telefone']

    tree = ttk.Treeview(tabela_frame, columns=list_header, show="headings", height=18)
    vsb = ttk.Scrollbar(tabela_frame, orient="vertical", command=tree.yview)
    hsb = ttk.Scrollbar(tabela_frame, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

    tree.grid(row=0, column=0, sticky="nsew")
    vsb.grid(row=0, column=1, sticky="ns")
    hsb.grid(row=1, column=0, sticky="ew")

    tabela_frame.grid_rowconfigure(0, weight=1)
    tabela_frame.grid_columnconfigure(0, weight=1)

    larguras = [60, 150, 150, 180, 250, 150]

    for i, col in enumerate(list_header):
        tree.heading(col, text=col)

        tree.column(
            col,
            width=larguras[i],
            anchor='center'
        )

    for item in dados:
        tree.insert('', 'end', values=item)


# Função para -->INSERIR<-- um novo Livro
def novo_livro():
    global img_save

    def add():
        title = e_titulo.get()
        author = e_autor.get()
        publisher = e_editora.get()
        year = e_ano.get()
        isbn = e_isbn.get()
        category = e_categoria.get()
        description = e_descricao.get("1.0", END).strip()

        lista = [title, author, publisher, year, isbn, category, description]

        for item in lista:
            if item == "":
                messagebox.showerror("Erro", "Preencha todos os campos!")
                return

        insert_book(title, author, publisher, year, isbn, category, description)

        messagebox.showinfo("Sucesso", "Livro cadastrado com sucesso!")

        e_titulo.delete(0, END)
        e_autor.delete(0, END)
        e_editora.delete(0, END)
        e_ano.delete(0, END)
        e_isbn.delete(0, END)
        e_categoria.delete(0, END)
        e_descricao.delete("1.0", END)

    # Limpa tela
    for widget in frameRight.winfo_children():
        widget.destroy()

    card = Frame(frameRight, bg=co1, bd=1, relief="solid", padx=30, pady=25)
    card.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

    frameRight.grid_rowconfigure(0, weight=1)
    frameRight.grid_columnconfigure(0, weight=1)

    card.grid_columnconfigure(1, weight=1)

    # Cabeçalho
    icon_label = Label(card, text="📘", font=('Segoe UI Emoji', 28), bg=co1, fg=co2)
    icon_label.grid(row=0, column=0, padx=(0, 15), sticky="w")

    titulo = Label(card, text="Inserir Novo Livro", font=('Segoe UI', 24, 'bold'), bg=co1, fg=co4)
    titulo.grid(row=0, column=1, sticky="w")

    linha = Frame(card, height=3, bg=co2)
    linha.grid(row=1, column=0, columnspan=2,sticky="ew",pady=(10, 20))

    # Campos
    Label(card, text="Título", bg=co1, fg=co4, font=('Segoe UI', 13)).grid(row=2, column=0, sticky="w", pady=10)

    e_titulo = Entry(card, font=('Segoe UI', 12))
    e_titulo.grid(row=2, column=1, sticky="ew", pady=10, ipady=8)

    Label(card, text="Autor", bg=co1, fg=co4, font=('Segoe UI', 13)).grid(row=3, column=0, sticky="w", pady=10)

    e_autor = Entry(card, font=('Segoe UI', 12))
    e_autor.grid(row=3, column=1, sticky="ew", pady=10, ipady=8)

    Label(card, text="Editora", bg=co1, fg=co4, font=('Segoe UI', 13)).grid(row=4, column=0, sticky="w", pady=10)

    e_editora = Entry(card, font=('Segoe UI', 12))
    e_editora.grid(row=4, column=1, sticky="ew", pady=10, ipady=8)

    Label(card, text="Ano de Publicação", bg=co1, fg=co4, font=('Segoe UI', 13)).grid(row=5, column=0, sticky="w", pady=10)

    e_ano = Entry(card, font=('Segoe UI', 12))
    e_ano.grid(row=5, column=1, sticky="ew", pady=10, ipady=8)

    Label(card, text="ISBN", bg=co1, fg=co4, font=('Segoe UI', 13)).grid(row=6, column=0, sticky="w", pady=10)

    e_isbn = Entry(card, font=('Segoe UI', 12))
    e_isbn.grid(row=6, column=1, sticky="ew", pady=10, ipady=8)

    Label(card, text="Categoria", bg=co1, fg=co4, font=('Segoe UI', 13)).grid(row=7, column=0, sticky="w", pady=10)

    e_categoria = Entry(card, font=('Segoe UI', 12))
    e_categoria.grid(row=7, column=1, sticky="ew", pady=10, ipady=8)

    Label(card, text="Descrição", bg=co1, fg=co4, font=('Segoe UI', 13)).grid(row=8, column=0, sticky="nw", pady=10)

    e_descricao = Text(card, font=('Segoe UI', 12), height=5, relief='solid', bd=1)
    e_descricao.grid(row=8, column=1, sticky="ew", pady=10, ipady=8)

    # Frame do botão
    button_frame = Frame(card, bg=co1)
    button_frame.grid(row=9, column=0, columnspan=2, sticky="ew", pady=(20, 0))

    img_save = Image.open(IMG_DIR / "save.png")
    img_save = img_save.resize((20, 20))
    img_save = ImageTk.PhotoImage(img_save)

    b_save = Button(button_frame, image=img_save, compound=LEFT, command=add, text="  Salvar", bg=co2, fg=co1, activebackground=co3, activeforeground=co1, relief=FLAT, cursor="hand2", padx=20, pady=12, font=('Segoe UI', 12, 'bold'))
    b_save.pack(anchor="w")


# Função para -->VER<-- Livros
def ver_livros():

    for widget in frameRight.winfo_children():
        widget.destroy()

    # CARD PRINCIPAL
    card = Frame(frameRight, bg=co1, bd=1, relief="solid")
    card.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)

    # RESPONSIVIDADE
    frameRight.grid_rowconfigure(0, weight=1)
    frameRight.grid_columnconfigure(0, weight=1)

    card.grid_rowconfigure(2, weight=1)
    card.grid_columnconfigure(0, weight=1)

    # TOPO
    top = Frame(card, bg=co1)
    top.grid(row=0, column=0, sticky="ew", padx=30, pady=(25, 15))
    top.grid_columnconfigure(1, weight=1)

    icon = Label(top, text="📚", font=("Segoe UI Emoji", 30), bg=co1, fg=co2)
    icon.grid( row=0, column=0, padx=(0, 15))

    titulo = Label(top, text="Todos os Livros Cadastrados", font=("Segoe UI", 24, "bold"), bg=co1, fg=co4)
    titulo.grid(row=0, column=1, sticky="w")

    # Linha azul
    linha = Frame(card, height=3, bg=co2)
    linha.grid(row=1, column=0, sticky="ew", padx=30, pady=(0, 20))

    # DADOS
    dados = show_books()

    if not dados:
        vazio = Label(card, text="Nenhum livro cadastrado.", font=("Segoe UI", 13), bg=co1, fg=co8)
        vazio.grid(row=2, column=0, pady=40)
        return

    # TABELA
    tabela_frame = Frame(card, bg=co1)
    tabela_frame.grid(row=2, column=0, sticky="nsew", padx=25, pady=(0, 25))

    tabela_frame.grid_rowconfigure(0, weight=1)
    tabela_frame.grid_columnconfigure(0, weight=1)

    list_header = ['ID', 'Título', 'Autor', 'Editora', 'Ano', 'ISBN', 'Categoria', 'Descrição']

    tree = ttk.Treeview(tabela_frame, columns=list_header, show="headings")

    # Scrollbars
    vsb = ttk.Scrollbar(tabela_frame, orient="vertical", command=tree.yview)
    hsb = ttk.Scrollbar(tabela_frame, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

    # POSICIONAMENTO
    tree.grid(row=0, column=0, sticky="nsew")
    vsb.grid( row=0, column=1, sticky="ns")
    hsb.grid(row=1, column=0, sticky="ew")


    # ESTILO DA TABELA
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", background=co1, foreground=co4, rowheight=38, fieldbackground=co1, font=("Segoe UI", 11))
    style.configure("Treeview.Heading", background=co2, foreground=co1, font=("Segoe UI", 11, "bold"), relief="flat")
    style.map("Treeview", background=[("selected", co7)], foreground=[("selected", co0)])


    # LARGURA DAS COLUNAS
    larguras = [60, 260, 180, 180, 100, 180, 180, 500]

    for i, col in enumerate(list_header):
        tree.heading(col, text=col)
        tree.column(col, width=larguras[i], anchor="w")

    # INSERE DADOS
    for item in dados:
        tree.insert("", "end", values=item)


# Função para --> realizar<-- emprestimos de Livros
def emprestimo():
    global img_save

    def add():
        user_id = e_id_usuario.get()
        book_id = e_id_livro.get()
        loan_date = datetime.today().strftime("%Y-%m-%d")

        if not user_id or not book_id:
            messagebox.showerror("Erro", "Preencha todos os campos!")
            return

        try:
            insert_loan(user_id, book_id, loan_date,None)

            messagebox.showinfo("Sucesso", "Empréstimo realizado com sucesso!")

            e_id_usuario.delete(0, END)
            e_id_livro.delete(0, END)

        except Exception as e:
            messagebox.showerror("Erro", f"Não foi possível registrar o empréstimo.\n\n{e}")

    # Limpa a área direita
    for widget in frameRight.winfo_children():
        widget.destroy()

    # Card principal
    card = Frame(frameRight, bg=co1, bd=1, relief="solid", padx=30, pady=25)
    card.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

    frameRight.grid_rowconfigure(0, weight=1)
    frameRight.grid_columnconfigure(0, weight=1)

    card.grid_columnconfigure(1, weight=1)

    # Cabeçalho
    icon_label = Label(card, text="📚", font=('Segoe UI Emoji', 28), bg=co1, fg=co2)
    icon_label.grid(row=0, column=0, padx=(0, 15), sticky="w")

    titulo = Label(card, text="Realizar Empréstimo", font=('Segoe UI', 24, 'bold'), bg=co1, fg=co4)
    titulo.grid(row=0, column=1, sticky="w")

    linha = Frame(card, height=3, bg=co2)
    linha.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(10, 20))

    # ID Usuário
    Label(card, text="ID do Usuário", font=('Segoe UI', 13), bg=co1, fg=co4).grid(row=2, column=0, sticky="w", pady=10)

    e_id_usuario = Entry(card, font=('Segoe UI', 12), relief='solid', bd=1)
    e_id_usuario.grid(row=2, column=1, sticky="ew", pady=10, ipady=8)

    # ID Livro
    Label(card, text="ID do Livro", font=('Segoe UI', 13), bg=co1, fg=co4).grid(row=3, column=0, sticky="w", pady=10)

    e_id_livro = Entry(card, font=('Segoe UI', 12), relief='solid', bd=1)
    e_id_livro.grid(row=3, column=1, sticky="ew", pady=10, ipady=8)

    # Data do empréstimo
    Label(card, text=f"Data do Empréstimo: {datetime.today().strftime('%d/%m/%Y')}", font=('Segoe UI', 11), bg=co1, fg=co8).grid(row=4, column=1, sticky="w", pady=(0, 20))

    # Frame botão
    button_frame = Frame(card, bg=co1)
    button_frame.grid(row=5, column=0, columnspan=2, sticky="ew")

    img_save = Image.open(IMG_DIR / "save.png")
    img_save = img_save.resize((20, 20))
    img_save = ImageTk.PhotoImage(img_save)

    b_save = Button(button_frame, image=img_save, compound=LEFT, command=add, text="  Registrar Empréstimo", bg=co2, fg=co1, activebackground=co3, activeforeground=co1, relief=FLAT, cursor="hand2", padx=20, pady=12, font=('Segoe UI', 12, 'bold'))
    b_save.pack(anchor="w")


# Função para --> exibir<-- todos os Livros emprestados
def exibir_livros():

    for widget in frameRight.winfo_children():
        widget.destroy()

    card = Frame(frameRight, bg=co1, bd=1, relief="solid", padx=25, pady=20)
    card.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

    frameRight.grid_rowconfigure(0, weight=1)
    frameRight.grid_columnconfigure(0, weight=1)

    # Cabeçalho
    icon_label = Label(card, text="📚", font=('Segoe UI Emoji', 28), bg=co1, fg=co2)
    icon_label.grid(row=0, column=0, padx=(0, 15), sticky="w")

    titulo = Label(card, text="Histórico de Emprestimos", font=('Segoe UI', 24, 'bold'), bg=co1, fg=co4)
    titulo.grid(row=0, column=1, sticky="w")

    linha = Frame(card, height=3, bg=co2)
    linha.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(10, 20))

    # Dados
    dados = []

    books_on_loan = get_books_on_loan()

    if not books_on_loan:
        Label(card, text="Nenhum histórico de empréstimos.", font=('Segoe UI', 12), bg=co1).grid(row=2, column=0, columnspan=2, pady=20)
        return

    for book in books_on_loan:
        status = "Devolvido" if book[5] else "Emprestado"
        dado = [f"{book[2]}", f"{book[0]}", f"{book[1]} {book[3]}", f"{book[4]}", f"{book[5] if book[5] else '-'}", status]
        dados.append(dado)

    # Tabela
    list_header = ['ID', 'Título', 'Nome do Usuário', 'Data Empréstimo', 'Data Devolução', 'Status']

    tabela_frame = Frame(card, bg=co1)
    tabela_frame.grid(row=2, column=0, columnspan=2, sticky="nsew")

    card.grid_rowconfigure(2, weight=1)
    card.grid_columnconfigure(1, weight=1)

    tree = ttk.Treeview(tabela_frame, columns=list_header, show='headings', height=18)
    vsb = ttk.Scrollbar(tabela_frame, orient="vertical", command=tree.yview)
    hsb = ttk.Scrollbar(tabela_frame, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

    tree.grid(row=0, column=0, sticky='nsew')
    vsb.grid(row=0, column=1, sticky='ns')
    hsb.grid(row=1, column=0, sticky='ew')

    tabela_frame.grid_rowconfigure(0, weight=1)
    tabela_frame.grid_columnconfigure(0, weight=1)

    larguras = [60, 250, 250, 150, 150, 120]

    for i, col in enumerate(list_header):
        tree.heading(col, text=col)
        tree.column(col, width=larguras[i], anchor='center')

    for item in dados:
        tree.insert('', 'end', values=item)


# Função para --> Devolução<-- de um emprestimo
def devolucao():
    global img_save

    def add():

        loan_id = e_id_emprestimo.get()
        return_date = e_data_retorno.get()

        lista = [loan_id, return_date]

        for item in lista:
            if item == '':
                messagebox.showerror("Erro", "Preencha todos os campos!")
                return

        return_loan(loan_id, return_date)

        messagebox.showinfo("Sucesso", "Livro devolvido com sucesso!")

        e_id_emprestimo.delete(0, END)
        e_data_retorno.delete(0, END)

    # Limpa a área direita
    for widget in frameRight.winfo_children():
        widget.destroy()

    # Card principal
    card = Frame(frameRight, bg=co1, bd=1, relief="solid", padx=30, pady=25)
    card.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

    frameRight.grid_rowconfigure(0, weight=1)
    frameRight.grid_columnconfigure(0, weight=1)

    # Ícone
    icon_label = Label(card, text="🔄", font=('Segoe UI Emoji', 28), bg=co1, fg=co2)
    icon_label.grid(row=0, column=0, padx=(0, 15), sticky="w")

    # Título
    titulo = Label(card, text="Devolução de Empréstimo", font=('Segoe UI', 24, 'bold'), bg=co1, fg=co4)
    titulo.grid(row=0, column=1, sticky="w", pady=(0, 15))

    # Linha azul
    linha = Frame(card, height=3, bg=co2)
    linha.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 20))

    card.grid_columnconfigure(1, weight=1)

    # Campo ID empréstimo
    lbl_id = Label(card, text="ID do Empréstimo", font=('Segoe UI', 13), bg=co1, fg=co4)
    lbl_id.grid(row=2, column=0, sticky="w", pady=12)

    e_id_emprestimo = Entry(card, font=('Segoe UI', 12), relief='solid', bd=1)
    e_id_emprestimo.grid(row=2, column=1, sticky="ew", pady=12, ipady=10)

    # Campo data devolução
    lbl_data = Label(card, text="Data da Devolução (AAAA-MM-DD)", font=('Segoe UI', 13), bg=co1, fg=co4)
    lbl_data.grid(row=3, column=0, sticky="w", pady=12)

    e_data_retorno = Entry(card, font=('Segoe UI', 12), relief='solid', bd=1)
    e_data_retorno.grid(row=3, column=1, sticky="ew", pady=12, ipady=10)

    # Área do botão
    button_frame = Frame(card, bg=co1)
    button_frame.grid(row=4, column=0, columnspan=2, sticky="ew", pady=(20, 0))

    # Ícone salvar
    img_save = Image.open(IMG_DIR / "save.png")
    img_save = img_save.resize((20, 20))
    img_save = ImageTk.PhotoImage(img_save)

    # Botão
    b_save = Button(button_frame, image=img_save, compound=LEFT, command=add, text="  Confirmar Devolução", bg=co2, fg=co1, activebackground=co3, activeforeground=co1, relief=FLAT, cursor="hand2", padx=20, pady=12, font=('Segoe UI', 12, 'bold'))
    b_save.pack(anchor="w")

def tela_recomendacao():

    for widget in frameRight.winfo_children():
        widget.destroy()

    card = Frame(frameRight, bg=co1, bd=1, relief="solid", padx=25, pady=20)
    card.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

    frameRight.grid_rowconfigure(0, weight=1)
    frameRight.grid_columnconfigure(0, weight=1)

    Label(card, text="🤖 Recomendações Inteligentes", font=('Segoe UI', 24, 'bold'), bg=co1, fg=co4).grid(row=0, column=0, sticky="w")
    linha = Frame(card, height=3, bg=co2)
    linha.grid(row=1, column=0, sticky="ew", pady=(10,20))

    dados = recomendar_livros()

    if not dados:
        Label(card, text="Nenhuma recomendação disponível.", font=('Segoe UI', 12), bg=co1, fg=co8).grid(row=2, column=0, pady=20)
        return

    agrupado = {}
    for item in dados:
        agrupado.setdefault(item["livro"], []).append(item)

    canvas = Canvas(card, bg=co1, highlightthickness=0)
    scrollbar = ttk.Scrollbar(card, orient="vertical", command=canvas.yview)
    container = Frame(canvas, bg=co1)

    container.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0,0), window=container, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.grid(row=2, column=0, sticky="nsew")
    scrollbar.grid(row=2, column=1, sticky="ns")

    card.grid_rowconfigure(2, weight=1)
    card.grid_columnconfigure(0, weight=1)

    row = 0
    for livro_base, recomendacoes in agrupado.items():
        Label(container, text=f"📘 {livro_base}", font=('Segoe UI', 14, 'bold'), bg=co1, fg=co2).grid(row=row, column=0, sticky="w", pady=(15, 5))
        row += 1
        recomendacoes = sorted(recomendacoes, key=lambda x: x["similaridade"], reverse=True)[:3]
        for rec in recomendacoes:
            Label(container, text=f"   → {rec['recomendado']} ({rec['similaridade']:.2f}%)", font=('Segoe UI', 11), bg=co1, fg=co4).grid(row=row, column=0, sticky="w")
            row += 1

# FRAME CENTRAL ---------------------------------------
home_frame = Frame(frameRight, bg=co11)
home_frame.place(relx=0.5, rely=0.5, anchor="center")

welcome = Label(home_frame, text="📚 Bem-vindo ao Sistema da Biblioteca", bg=co11, fg=co4, font=("Segoe UI", 28, "bold"))
welcome.pack(pady=(0, 15))

subtitle = Label(home_frame, text="Escolha uma opção no menu lateral para começar.", bg=co11, fg=co8, font=("Segoe UI", 14))
subtitle.pack()

descricao = Label(home_frame, text="Gerencie usuários, livros, empréstimos e recomendações inteligentes.", bg=co11, fg=co10, font=("Segoe UI", 11))
descricao.pack(pady=10)

window.mainloop()