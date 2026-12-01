import tkinter as tk
from tkinter import ttk, messagebox
from arquivo import carregar_acervo
from utils import formatar_titulo, calcular_valor_acervo

def preencher_tabela(tabela, livros):
    # Exibe os livros cadastrados na tabela.
    for item in tabela.get_children():
        tabela.delete(item)

    for livro in livros:
        tabela.insert("", "end", values=(
            livro["codigo"],
            formatar_titulo(livro["titulo"]),
            livro["autor"],
            livro["genero"],
            "R$ " + format(livro["preco"], ".2f"),
            livro["quantidade"]
        ))

def main():
    # Cria a interface gráfica do sistema.
    livros, proximo_codigo = carregar_acervo()

    janela = tk.Tk()
    janela.title("Sebo Encontro dos Rios")
    janela.geometry("1200x650")
    janela.minsize(1000, 500)
    janela.configure(bg="#F4F0E7")

    # Coluna lateral:

    menu = tk.Frame(janela, bg="#213D33", width=220)
    menu.pack(side="left", fill="y")
    menu.pack_propagate(False)

    titulo = tk.Label(
        menu,
        text="SEBO\nEncontro dos Rios",
        font=("Arial", 18, "bold"),
        bg="#213D33",
        fg="white"
    )

    titulo.pack(pady=30)

    # Área principal:
    conteudo = tk.Frame(janela, bg="#F4F0E7")
    conteudo.pack(fill="both", expand=True)

    # Botões do menu lateral:
    opcoes = (
        "Cadastrar livro",
        "Listar acervo",
        "Buscar livro",
        "Editar livro",
        "Registar venda",
        "Excluir livro",
        "Relatórios"
    )

    for opcao in opcoes:
        botao = tk.Button(
            menu,
            text=opcao,
            font=("Arial", 12),
            bg="#345447",
            fg="white",
            activebackground="#486C59",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            state="disabled"
        )

        botao.pack(fill="x", pady=15, padx=5)
    botao_sair = tk.Button(
        menu,
        text="Sair do sistema",
        command=janela.destroy,
        font=("Arial", 12),
        bg="#486C59",
        fg="white",
        relief="flat",
        cursor="hand2"
    )

    botao_sair.pack(side="bottom", fill="x", pady=15, padx=20)

    # Área de listagem:
    titulo_acervo = tk.Label(
        conteudo,
        text="Acervo de livros",
        font=("Arial", 24, "bold"),
        bg="#F4F0E7",
        fg="#213D33"
    )

    titulo_acervo.pack(pady=20)

    informacoes = tk.Label(
        conteudo,
        text=f"Títulos cadastrados: {len(livros)}",
        font=("Arial", 14),
        bg="#F4F0E7",
        fg="#213D33"
    )

    informacoes.pack(pady=5)

    valor = calcular_valor_acervo(livros)
    valor_acervo = tk.Label(
        conteudo,
        text=f"Valor do acervo: R$ {valor:.2f}",
        font=("Arial", 14),
        bg="#F4F0E7",
        fg="#213D33"
    )

    valor_acervo.pack(pady=5)

    # Tabela de livros:
    colunas = (
        "codigo",
        "titulo",
        "autor",
        "genero",
        "preco",
        "quantidade"
    )

    tabela = ttk.Treeview(
        conteudo,
        columns=colunas,
        show="headings",
        height=15
    )

    tabela.heading("codigo", text="Código")
    tabela.heading("titulo", text="Título")
    tabela.heading("autor", text="Autor")
    tabela.heading("genero", text="Gênero")
    tabela.heading("preco", text="Preço")
    tabela.heading("quantidade", text="Estoque")

    tabela.column("codigo", width=60, anchor="center")
    tabela.column("titulo", width=220)
    tabela.column("autor", width=150)
    tabela.column("genero", width=100)
    tabela.column("preco", width=90, anchor="center")
    tabela.column("quantidade", width=70, anchor="center")

    tabela.pack(fill="both", expand=True, padx=20, pady=20)
    preencher_tabela(tabela, livros)

    janela.mainloop()

if __name__ == "__main__":
    main()