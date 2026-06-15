# 📚 Biblioteca Python

Sistema de gerenciamento de biblioteca desenvolvido em Python com interface gráfica utilizando Tkinter e banco de dados SQLite.

## 🚀 Funcionalidades

* Cadastro de usuários
* Listagem de usuários cadastrados
* Cadastro de livros
* Listagem de livros disponíveis
* Registro de empréstimos
* Controle de devoluções
* Armazenamento dos dados em banco SQLite
* Interface gráfica amigável com Tkinter

## 🛠️ Tecnologias Utilizadas

* Python 3
* Tkinter
* SQLite3
* Pillow (PIL)

## 📂 Estrutura do Projeto

```text
Livro/
│
├── dados.py           # Criação das tabelas do banco
├── view.py            # Operações CRUD
├── screen.py          # Interface gráfica
├── recomendacao.py    # Sistema de recomendação
├── data.db            # Banco de dados SQLite
└── requeriments.py    # Dependências do projeto
```

## ⚙️ Instalação

Clone o repositório:

```bash
git clone https://github.com/kaythkevellyn/Biblioteca-Python.git
```

Acesse a pasta do projeto:

```bash
cd Biblioteca-Python
```

Crie e ative um ambiente virtual:

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux/Mac

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install pillow
```

## ▶️ Como Executar

Primeiro crie o banco de dados:

```bash
python dados.py
```

Depois execute o sistema:

```bash
python screen.py
```

## 🗄️ Banco de Dados

O sistema utiliza SQLite para armazenamento local dos dados.

As tabelas criadas são:

* usuarios
* livros
* emprestimos

## 📸 Interface

O sistema possui interface gráfica desenvolvida com Tkinter para facilitar o gerenciamento de livros e usuários.

---

Projeto desenvolvido para fins de aprendizado e prática de Python, SQLite e desenvolvimento de interfaces gráficas.
