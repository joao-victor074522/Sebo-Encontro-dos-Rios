import tkinter as tk
from tkinter import ttk, messagebox
from arquivo import carregar_acervo
from utils import formatar_titulo, calcular_valor_acervo
from dados import GENEROS, ESTADOS
from crud import cadastrar_registro
from crud import consultar_livros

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

def abrir_cadastro(janela, ao_salvar):
    # Abre uma janela para cadastrar um novo livro.

    cadastro = tk.Toplevel(janela)
    cadastro.title("Cadastrar livro")
    cadastro.geometry("450x620")
    cadastro.resizable(False, False)
    cadastro.configure(bg="#F4F0E7")

    cadastro.transient(janela)
    cadastro.grab_set()

    titulo = tk.Label(
        cadastro,
        text="Cadastrar livro",
        font=("Arial", 22, "bold"),
        bg="#F4F0E7",
        fg="#213D33"
    )
    titulo.pack(pady=15)

    formulario = tk.Frame(cadastro, bg="#F4F0E7")
    formulario.pack(fill="x", padx=25)

    campos = (
        ("titulo", "Título"),
        ("autor", "Autor"),
        ("isbn", "ISBN"),
        ("genero", "Gênero"),
        ("estado", "Estado de conservação"),
        ("preco", "Preço (R$)"),
        ("quantidade", "Quantidade em estoque")
    )

    entradas = {}
    for chave, texto in campos:
        rotulo = tk.Label(
            formulario,
            text=texto,
            font=("Arial", 11, "bold"),
            bg="#F4F0E7",
            fg="#213D33"
        )
        rotulo.pack(anchor="w", pady=(8, 2))

        if chave == "genero":
            entrada = ttk.Combobox(
                formulario,
                values=GENEROS,
                state="readonly",
                font=("Arial", 11)
            )
        elif chave == "estado":
            entrada = ttk.Combobox(
                formulario,
                values=ESTADOS,
                state="readonly",
                font=("Arial", 11)
            )
        else:
            entrada = tk.Entry(
                formulario,
                font=("Arial", 11)
            )

        entrada.pack(fill="x", ipady=3)
        entradas[chave] = entrada
    def salvar():
        # Envia os dados preenchidos para o cadastro.
        dados = {chave: entrada.get() for chave, entrada in entradas.items()}
        try:
            ao_salvar(dados)
        except ValueError as erro:
            messagebox.showerror(
                "Dados inválidos", str(erro), parent=cadastro
            )
            return
        except OSError as erro:
            messagebox.showerror(
                "Erro ao salvar", str(erro), parent=cadastro
            )
            return

        messagebox.showinfo(
            "Sucesso", "Livro cadastrado com sucesso!", parent=cadastro
        )

        cadastro.destroy()
    botao_salvar = tk.Button(
        cadastro,
        text="Salvar livro",
        command=salvar,
        font=("Arial", 12),
        bg="#345447",
        fg="white",
        cursor="hand2",
        relief="flat"
    )
    botao_salvar.pack(fill="x", padx=25, pady=(20, 5))

    botao_cancelar = tk.Button(
        cadastro,
        text="Cancelar",
        command=cadastro.destroy,
        font=("Arial", 12),
        bg="#DEDAD0",
        relief="flat",
        cursor="hand2"
    )
    botao_cancelar.pack(fill="x", pady=25, padx=5)

def abrir_busca(janela, livros, tabela):
    # Abre uma janela para buscar livros no acervo.
    busca = tk.Toplevel(janela)
    busca.title("Buscar livro")
    busca.geometry("400x320")
    busca.resizable(False, False)
    busca.configure(bg="#F4F0E7")

    busca.transient(janela)
    busca.grab_set()

    titulo = tk.Label(
        busca,
        text="Buscar no acervo",
        font=("Arial", 22, "bold"),
        bg="#F4F0E7",
        fg="#213D33"
    )
    titulo.pack(pady=15)

    rotulo = tk.Label(
        busca,
        text="Tipo de busca",
        font=("Arial", 12),
        bg="#F4F0E7",
        fg="#213D33"
    )
    rotulo.pack()

    tipo = tk.StringVar(value="titulo")

    opcoes = tk.Frame(busca, bg="#F4F0E7")
    opcoes.pack(pady=5)

    tk.Radiobutton(
        opcoes,
        text="Código",
        variable=tipo,
        value="codigo",
        bg="#F4F0E7",
    ).pack(side="left", padx=10)
    tk.Radiobutton(
        opcoes,
        text="Título",
        variable=tipo,
        value="titulo",
        bg="#F4F0E7",
    ).pack(side="left", padx=10)

    rotulo_consulta = tk.Label(
        busca,
        text="Digite o valor da busca",
        font=("Arial", 12),
        bg="#F4F0E7",
        fg="#213D33"
    )
    rotulo_consulta.pack(pady=5)

    entrada = tk.Entry(
        busca,
        font=("Arial", 12)
    )

    entrada.pack(fill="x", padx=25, ipady=3)
    entrada.focus_set()

    def buscar():
        # Busca e apresenta os resultados.

        consulta = entrada.get().strip()

        if consulta == "":
            messagebox.showerror(
                "Erro", "Informe um código ou título.", parent=busca
            )
            return
        try:
            if tipo.get() == "codigo":
                if int(consulta) <= 0:
                    raise ValueError
            encontrados = consultar_livros(livros, tipo.get(), consulta)
        except ValueError:
            messagebox.showerror(
                "Erro", "Informe um código válido.", parent=busca
            )
            return
        preencher_tabela(tabela, encontrados)

        if not encontrados:
            messagebox.showinfo(
                "Busca", "Nenhum livro encontrado.", parent=busca
            )

        busca.destroy()

    botao_buscar = tk.Button(
        busca,
        text="Buscar",
        command=buscar,
        font=("Arial", 12),
        bg="#345447",
        fg="white",
        cursor="hand2",
        relief="flat"
    )

    botao_buscar.pack(fill="x", padx=25, pady=(20, 5))
    botao_cancelar = tk.Button(
        busca,
        text="Cancelar",
        command=busca.destroy,
        font=("Arial", 12),
        bg="#DEDAD0",
        relief="flat",
        cursor="hand2"
    )

    botao_cancelar.pack(fill="x", pady=25, padx=5)
        




def main():
    # Cria a interface gráfica do sistema.
    livros, proximo_codigo = carregar_acervo()
    isbns_usados = {livro["isbn"] for livro in livros}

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
        if opcao == "Cadastrar livro":
            botao_cadastrar = botao
        elif opcao == "Listar acervo":
            botao_listar = botao
        elif opcao == "Buscar livro":
            botao_buscar = botao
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

    def atualizar_acervo():
        # atualiza a tabela e as informações do acervo.
        preencher_tabela(tabela, livros)
        informacoes.configure(
            text=f"Títulos cadastrados: {len(livros)}"
        )
        valor = calcular_valor_acervo(livros)

        valor_acervo.configure(
            text=f"Valor do acervo: R$ {valor:.2f}"
        )

    def salvar_cadastro(dados):
        # Cadastra o livro e atualiza a tabela.
        nonlocal proximo_codigo

        proximo_codigo = cadastrar_registro(
            livros, isbns_usados, proximo_codigo, dados
        )
        atualizar_acervo()

    botao_cadastrar.configure(
        state="normal",
        command=lambda: abrir_cadastro(janela, salvar_cadastro)
    )

    botao_listar.configure(
        state="normal",
        command=atualizar_acervo
    )

    botao_buscar.configure(
        state="normal",
        command=lambda: abrir_busca(janela, livros, tabela)
    )

    janela.mainloop()

if __name__ == "__main__":
    main()
