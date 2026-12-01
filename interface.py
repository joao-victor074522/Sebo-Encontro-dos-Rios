import tkinter as tk
from tkinter import ttk, messagebox
from arquivo import carregar_acervo
from utils import (
    formatar_titulo,
    calcular_valor_acervo,
    livros_estoque_baixo,
    contar_generos
)
from dados import GENEROS, ESTADOS
from crud import cadastrar_registro
from crud import consultar_livros
from crud import editar_registro, excluir_registro
from crud import registrar_venda_registro, calcular_total_venda

def configurar_estilo(janela):
    # Configura a aparência dos componentes gráficos.

    estilo= ttk.Style(janela)
    estilo.theme_use("clam")

    estilo.configure(
        "Treeview",
        background="#FFFFFF",
        foreground="#213D33",
        fieldbackground="#FFFFFF",
        rowheight=32,
        font=("Arial", 11)
    )

    estilo.configure(
        "Treeview.Heading",
        background="#345447",
        foreground="white",
        font=("Arial", 11, "bold"),
        relief="flat"
    )

    estilo.map(
        "Treeview.Heading",
        background=[("active", "#486C59")],
        foreground=[("selected", "white")]
    )

    estilo.map(
        "Treeview.Heading",
        background=[("active", "#486C59")]
    )

def formatar_moeda(valor):
    # Formata um valor para o padrão monetário brasileiro.

    texto = format(valor, ",.2f")
    texto = texto.replace(",", "@")
    texto = texto.replace(".", ",")
    texto = texto.replace("@", ".")

    return "R$ " + texto

def preencher_tabela(tabela, livros):
    # Exibe os livros cadastrados na tabela.
    for item in tabela.get_children():
        tabela.delete(item)

    tabela.tag_configure("par", background="#FFFFFF")
    tabela.tag_configure("impar", background="#EDF2EC")
    tabela.tag_configure("estoque_baixo", background="#FFF0CE")
    tabela.tag_configure("sem_estoque", background="#F8DEDA")

    for indice in range(len(livros)):
        livro = livros[indice]

        if livro["quantidade"] == 0:
            cor = "sem_estoque"
        elif livro["quantidade"] <= 2:
            cor = "estoque_baixo"
        elif indice % 2 == 0:
            cor = "par"
        else:
            cor = "impar"

        tabela.insert("", "end", values=(
            livro["codigo"],
            formatar_titulo(livro["titulo"]),
            livro["autor"],
            livro["genero"],
            formatar_moeda(livro["preco"]),
            livro["quantidade"]
        ), tags=(cor,))

def abrir_cadastro(janela, ao_salvar, livro_atual=None):
    # Abre uma janela para cadastrar um novo livro.

    cadastro = tk.Toplevel(janela)
    if livro_atual is None:
            texto_titulo = "Cadastrar livro"
            texto_cabecalho = "Novo livro"
            texto_botao = "Salvar livro"
            mensagem_sucesso = "Livro cadastrado com sucesso!"
    
    else:
            texto_titulo = "Editar livro"
            texto_cabecalho = "Editar livro"
            texto_botao = "Salvar alterações"
            mensagem_sucesso = "Livro atualizado com sucesso!"
    
    cadastro.title(texto_titulo)
    cadastro.title("Cadastrar livro")
    cadastro.geometry("450x620")
    cadastro.resizable(False, False)
    cadastro.configure(bg="#F4F0E7")

    cadastro.transient(janela)
    cadastro.grab_set()

    titulo = tk.Label(
        cadastro,
        text=texto_cabecalho,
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
        if livro_atual is not None:
            if chave == "genero" or chave == "estado":
                entrada.set(livro_atual[chave])
            else:
                entrada.insert(0, str(livro_atual[chave]))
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
            "Sucesso", mensagem_sucesso, parent=cadastro
        )

        cadastro.destroy()
    botao_salvar = tk.Button(
        cadastro,
        text=texto_botao,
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
        
def selecionar_livro(janela, tabela, livros):
    # Retorna o livro selecionado na tabela.
    selecionado = tabela.selection()

    if not selecionado:
        messagebox.showwarning(
            "Atenção",
            "Selecione um livro na tabela!",
            parent=janela
        )
        return None

    valores = tabela.item(selecionado[0], "values")
    codigo = int(valores[0])

    encontrados = consultar_livros(livros, "codigo", codigo)
    if encontrados:
        return encontrados[0]

    messagebox.showerror(
        "Erro",
        "Livro não encontrado!",
        parent=janela
    )

    return None

def abrir_venda(janela, livro, ao_vender):
    # Abre a janela de registro de venda.

    venda = tk.Toplevel(janela)
    venda.title("Registrar venda")
    venda.geometry("450x500")
    venda.resizable(False, False)
    venda.configure(bg="#F4F0E7")

    venda.transient(janela)
    venda.grab_set()

    titulo = tk.Label(
        venda,
        text="Registrar venda",
        font=("Arial", 22, "bold"),
        bg="#F4F0E7",
        fg="#213D33"
    )
    titulo.pack(pady=15)

    nome_livro = tk.Label(
        venda,
        text=livro["titulo"],
        font=("Arial", 15, "bold"),
        bg="#F4F0E7",
        fg="#213D33",
        wraplength=400
    )
    nome_livro.pack(pady=5)

    informacoes = (
        f"Preço unitário: {formatar_moeda(livro['preco'])}",
        f"Estado: {livro['estado']}",
        f"Estoque disponível: {livro['quantidade']}"
    )

    for texto in informacoes:
        tk.Label(
            venda,
            text=texto,
            font=("Arial", 12),
            bg="#F4F0E7",
            fg="#213D33"
        ).pack(pady=5)

    tk.Label(
        venda,
        text="Quantidade vendida:",
        font=("Arial", 12, "bold"),
        bg="#F4F0E7",
        fg="#213D33"
    ).pack(pady=(15, 5))

    quantidade_var = tk.StringVar(value="1")

    entrada_quantidade = tk.Entry(
        venda,
        textvariable=quantidade_var,
        font=("Arial", 12),
        justify="center"
    )

    entrada_quantidade.pack(fill="x", padx=25, ipady=4)

    if livro["estado"] == "Regular":
        texto_desconto = "Desconto aplicado: 20%"
    else:
        texto_desconto = "Sem desconto"

    tk.Label(
        venda,
        text=texto_desconto,
        font=("Arial", 11),
        bg="#F4F0E7",
        fg="#486C59"
    ).pack(pady=10)

    valor_total = tk.Label(
        venda,
        text="Valor total: R$ 0,00",
        font=("Arial", 18, "bold"),
        bg="#F4F0E7",
        fg="#213D33"
    )

    valor_total.pack(pady=10)

    def atualizar_total(*args):
        # Atualiza o valor conforme a quantidade digitada.

        try:
            quantidade = int(quantidade_var.get())
            total = calcular_total_venda(livro, quantidade)
            valor_total.configure(
                text=f"Valor total: {formatar_moeda(total)}"
            )
        except ValueError:
            valor_total.configure(
                text="Quantidade inválida!"
            )
    quantidade_var.trace_add("write", atualizar_total)
    atualizar_total()

    def confirmar():
        # Confirma a venda do livro.

        try:
            quantidade = int(quantidade_var.get())
            total = ao_vender(quantidade)
        except ValueError as erro:
            messagebox.showerror(
                "Venda inválida",
                str(erro),
                parent=venda
            )
            return
        except OSError as erro:
            messagebox.showerror(
                "Erro ao salvar",
                str(erro),
                parent=venda
            )
            return

        messagebox.showinfo(
            "Sucesso",
            f"Venda registrada!\nTotal: {formatar_moeda(total)}",
            parent=venda
        )

        venda.destroy()

    botao_confirmar = tk.Button(
        venda,
        text="Confirmar venda",
        command=confirmar,
        font=("Arial", 12),
        bg="#345447",
        fg="white",
        relief="flat",
        cursor="hand2"
    )

    botao_confirmar.pack(fill="x", padx=25, pady=(15,5))

    botao_cancelar = tk.Button(
        venda,
        text="Cancelar",
        command=venda.destroy,
        font=("Arial", 12),
        bg="#DEDAD0",
        relief="flat",
        cursor="hand2"
    )

    botao_cancelar.pack(fill="x", padx=25, pady=5)

def abrir_relatorios(janela, livros):
    # Exibe os relatórios do acervo.

    relatorios = tk.Toplevel(janela)
    relatorios.title("Relatórios")
    relatorios.geometry("700x650")
    relatorios.minsize(600, 600)
    relatorios.configure(bg="#F4F0E7")

    relatorios.transient(janela)
    relatorios.grab_set()

    titulo = tk.Label(
        relatorios,
        text="Relatórios do acervo",
        font=("Arial", 22, "bold"),
        bg="#F4F0E7",
        fg="#213D33"
    )

    titulo.pack(pady=15)

    quadro_estoque = tk.LabelFrame(
        relatorios,
        text="Livros com estoque baixo",
        font=("Arial", 12, "bold"),
        bg="#F4F0E7",
        fg="#213D33"
    )

    quadro_estoque.pack(fill="x", padx=20, pady=10)
    estoque_baixo = livros_estoque_baixo(livros)

    if not estoque_baixo:
        tk.Label(
            quadro_estoque,
            text="Nenhum livro com estoque baixo.",
            bg="#F4F0E7",
            fg="#213D33",
            font=("Arial", 11)
        ).pack(pady=15)
    else:
        colunas = ("codigo", "titulo", "quantidade")

        tabela_estoque = ttk.Treeview(
            quadro_estoque,
            columns=colunas,
            show="headings",
            height=5
        )

        tabela_estoque.heading("codigo", text="Código")
        tabela_estoque.heading("titulo", text="Título")
        tabela_estoque.heading("quantidade", text="Estoque")

        tabela_estoque.column(
            "codigo", width=70, anchor="center"
        )

        tabela_estoque.column("titulo", width=350)
        tabela_estoque.column("quantidade", width=80, anchor="center")
        tabela_estoque.pack(fill="x", padx=10, pady=10)

        for livro in estoque_baixo:
            tabela_estoque.insert("", "end", value=(
                livro["codigo"],
                formatar_titulo(livro["titulo"]),
                livro["quantidade"]
            ))

        quadro_generos = tk.LabelFrame(
            relatorios,
            text="Quantidade de títulos por gênero",
            font=("Arial", 12, "bold"),
            bg="#F4F0E7",
            fg="#213D33"
        )
        quadro_generos.pack(fill="x", padx=20, pady=10)

        contagem = contar_generos(livros)

        linha = 0
        coluna = 0

        for genero in contagem:
            rotulo = tk.Label(
                quadro_generos,
                text=f"{genero}: {contagem[genero]}",
                font=("Arial", 12),
                bg="#F4F0E7",
                fg="#213D33"
            )

            rotulo.grid(
                row=linha,
                column=coluna,
                padx=20,
                pady=5,
                sticky="w"
            )

            coluna += 1

            if coluna == 2:
                coluna = 0
                linha += 1

        quadro_generos.columnconfigure(0, weight=1)
        quadro_generos.columnconfigure(1, weight=1)


        quadro_valor = tk.LabelFrame(
            relatorios,
            text="Valor total do acervo",
            font=("Arial", 12, "bold"),
            bg="#F4F0E7",
            fg="#213D33"
        )

        quadro_valor.pack(fill="x", padx=20, pady=10)

        total = calcular_valor_acervo(livros)
        valor_total = tk.Label(
            quadro_valor,
            text=formatar_moeda(total),
            font=("Arial", 24, "bold"),
            bg="#F4F0E7",
            fg="#213D33"
        )

        valor_total.pack(pady=15)

        botao_fechar = tk.Button(
            relatorios,
            text="Fechar relatórios",
            command=relatorios.destroy,
            font=("Arial", 12),
            bg="#345447",
            fg="white",
            relief="flat",
            cursor="hand2"
        )

        botao_fechar.pack(fill="x", padx=20, pady=15)

def criar_indicador(quadro, titulo, valor):
    # Cria um indicador visual para o acervo.

    cartao = tk.Frame(
        quadro,
        bg="#FFFDF8",
        highlightbackground="#D9D4C7",
        highlightthickness=1
    )

    cartao.pack(
        side="left", fill="both",
        expand=True, padx=5
    )

    tk.Label(
        cartao,
        text=titulo,
        font=("Arial", 11),
        bg="#FFFDF8",
        fg="#68736B"
    ).pack(pady=(12, 5))

    rotulo_valor = tk.Label(
        cartao,
        text=valor,
        font=("Arial", 22, "bold"),
        bg="#FFFDF8",
        fg="#213D33"
    )

    rotulo_valor.pack(pady=(0, 12))

    return rotulo_valor

def main():
    # Cria a interface gráfica do sistema.
    livros, proximo_codigo = carregar_acervo()
    isbns_usados = {livro["isbn"] for livro in livros}

    janela = tk.Tk()
    janela.title("Sebo Encontro dos Rios")
    janela.geometry("1200x650")
    janela.minsize(1000, 500)
    janela.configure(bg="#F4F0E7")
    configurar_estilo(janela)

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
        elif opcao == "Editar livro":
            botao_editar = botao
        elif opcao == "Registar venda":
            botao_venda = botao
        elif opcao == "Excluir livro":
            botao_excluir = botao
        elif opcao == "Relatórios":
            botao_relatorios = botao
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

    quadro_indicadores = tk.Frame(
        conteudo,
        bg="#F4F0E7"
    )

    quadro_indicadores.pack(
        fill="x", padx=15, pady=10
    )

    informacoes = criar_indicador(
        quadro_indicadores,
        "Títulos cadastrados",
        str(len(livros))
    )

    quantidade_total = sum(
        livro["quantidade"] for livro in livros
    )

    exemplares = criar_indicador(
        quadro_indicadores,
        "Exemplares em estoque",
        str(quantidade_total)
    )

    valor_acervo = criar_indicador(
        quadro_indicadores,
        "Valor total do acervo",
        formatar_moeda(calcular_valor_acervo(livros))
    )

    # Tabela de livros:
    colunas = (
        "codigo",
        "titulo",
        "autor",
        "genero",
        "preco",
        "quantidade"
    )

    quadro_tabela = tk.Frame(
        conteudo,
        bg="#F4F0E7"
    )

    quadro_tabela.pack(
        fill="both", expand=True, padx=20, pady=20
    )

    tabela = ttk.Treeview(
        quadro_tabela,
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

    barra_rolagem = ttk.Scrollbar(
        quadro_tabela,
        orient="vertical",
        command=tabela.yview
    )

    tabela.configure(
        yscrollcommand=barra_rolagem.set
    )

    barra_rolagem.pack(side="right", fill="y")

    tabela.pack(
        side="left", fill="both", expand=True
    )

    preencher_tabela(tabela, livros)

    legenda = tk.Frame(
        conteudo,
        bg="#F4F0E7"
    )

    legenda.pack(
        fill="x", padx=20, pady=(0, 15)
    )

    cores = (
        ("Estoque normal", "#EDF2EC"),
        ("Estoque baixo", "#FFF0CE"),
        ("Sem estoque", "#F8DEDA")
    )

    for texto, cor in cores:

        tk.Label(
            legenda,
            text=texto,
            font=("Arial", 10),
            bg=cor,
            fg="#213D33",
            padx=10,
            pady=5
        ).pack(side="left", padx=5)

    def atualizar_acervo():
        # atualiza a tabela e as informações do acervo.
        preencher_tabela(tabela, livros)

        informacoes.configure(
            text=str(len(livros))
        )

        quantidade_total = sum(
            livro["quantidade"] for livro in livros
        )

        exemplares.configure(
            text=str(quantidade_total)
        )

        valor = calcular_valor_acervo(livros)

        valor_acervo.configure(
            text=formatar_moeda(valor)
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

    def editar_selecionado():
        # Abre a edição do livro selecionado.
        livro = selecionar_livro(janela, tabela, livros)

        if livro is None:
            return

        def salvar_edicao(dados):
            # Salva as alterações e atualiza a tabela.

            editar_registro(
                livros,
                isbns_usados,
                proximo_codigo,
                livro["codigo"],
                dados
            )

            atualizar_acervo()
        abrir_cadastro(janela, salvar_edicao, livro)

    def excluir_selecionado():
        # Exclui o livro selecionado após a confirmação.
        livro = selecionar_livro(janela, tabela, livros)

        if livro is None:
            return

        confirmacao = messagebox.askyesno(
            "Confirmar exclusão",
            f"Deseja excluir o livro {livro['titulo']}?",
            parent=janela
        )

        if not confirmacao:
            return

        try:
            excluir_registro(
                livros, isbns_usados,
                proximo_codigo,
                livro["codigo"]
            )
        except (ValueError, OSError) as erro:
            messagebox.showerror(
                "Erro",
                str(erro),
                parent=janela
            )
            return

        atualizar_acervo()

        messagebox.showinfo(
            "Sucesso",
            "Livro excluido com sucesso!",
            parent=janela
        )

    botao_editar.configure(
        state="normal",
        command=editar_selecionado
    )
    botao_excluir.configure(
        state="normal",
        command=excluir_selecionado
    )

    def vender_selecionado():
        # Registra a venda do livro selecionado:

        livro = selecionar_livro(janela, tabela, livros)

        if livro is None:
            return
        
        if livro["quantidade"] == 0:
            messagebox.showwarning(
                "Estoque",
                "Este livro está sem estoque!",
                parent=janela
            )
            return

        def salvar_venda(quantidade):
            # Salva a venda e atualiza o acervo.

            total = registrar_venda_registro(
                livros,
                proximo_codigo,
                livro["codigo"],
                quantidade
            )

            atualizar_acervo()

            return total

        abrir_venda(janela, livro, salvar_venda)

    botao_venda.configure(
        state="normal",
        command=vender_selecionado
    )

    botao_relatorios.configure(
        state="normal",
        command=lambda: abrir_relatorios(janela, livros)
    )

    janela.mainloop()

if __name__ == "__main__":
    main()
