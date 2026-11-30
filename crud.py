"""Leitura, validação de entradas e consulta do acervo."""

from arquivo import salvar_acervo
from dados import ESTADOS, GENEROS
from utils import formatar_titulo


def ler_nome():
    """Solicita um nome com pelo menos nome e sobrenome."""
    while True:
        nome = input("Nome completo: ").strip()

        if len(nome.split()) >= 2:
            return nome
        print("Informe nome e sobrenome!")

def ler_texto(mensagem):
    """Solicita um texto e rejeita entradas vazias."""
    while True:
        texto = input(mensagem).strip()

        if texto != "":
            return texto
        print("O campo não pode ficar vazio!")

def ler_numero(mensagem, tipo):
    """Lê preço positivo, quantidade não negativa ou código positivo."""
    while True:
        try:
            entrada = input(mensagem)
            if tipo == "preco":
                numero = float(entrada)
                if numero > 0:
                    return numero
            elif tipo == "quantidade":
                numero = int(entrada)
                # Correção: faltavam a validação e o retorno da quantidade.
                if numero >= 0:
                    return numero
            elif tipo == "codigo":
                numero = int(entrada)
                # Correção: o código válido também não era retornado.
                if numero > 0:
                    return numero

            print("Valor inválido! Tente novamente.")
        except ValueError:
            print("Digite um número válido!")

def ler_isbn(isbns_usados):
    """Solicita um ISBN de 13 dígitos que ainda não esteja cadastrado."""
    # Correção: o nome consultado diferia do parâmetro e causava NameError.
    while True:
        isbn = input("ISBN do livro: ").strip()

        if len(isbn) != 13:
            print("O ISBN deve possuir 13 dígitos!")
        elif not isbn.isdigit():
            print("O ISBN deve conter apenas números!")
        elif isbn in isbns_usados:
            print("ISBN já cadastrado!")
        else:
            return isbn

def ler_genero():
    """Solicita a escolha de um dos gêneros aceitos."""
    while True:
        print("\n==== GÊNEROS ====")

        for indice in range(len(GENEROS)):
            print(str(indice + 1) + " - " + GENEROS[indice])

        try:
            opcao = int(input("Escolha o gênero: "))
            if 1 <= opcao <= len(GENEROS):
                genero = GENEROS[opcao - 1]
                print("Gênero selecionado: " + genero)
                return genero
            print("Opção inválida! Tente novamente.")
        except ValueError:
            print("Digite uma opção válida!")

def ler_estado():
    """Solicita a escolha de um estado de conservação aceito."""
    while True:
        print("\n==== ESTADOS DE CONSERVAÇÃO ====")

        for indice in range(len(ESTADOS)):
            print(str(indice + 1) + " - " + ESTADOS[indice])

        try:
            opcao = int(input("Escolha o estado: "))
            if 1 <= opcao <= len(ESTADOS):
                estado = ESTADOS[opcao - 1]
                print("Estado selecionado: " + estado)
                return estado
            print("Opção inválida! Tente novamente.")
        except ValueError:
            print("Digite uma opção válida!")

def buscar_indice(livros, codigo):
    """Retorna o índice do livro pelo código, ou -1 se não existir."""
    for indice in range(len(livros)):
        if livros[indice]["codigo"] == codigo:
            return indice
    return -1

def cadastrar_livros(livros, isbns_usados, proximo_codigo):
    """Cadastra um livro e retorna próximo código."""
    titulo = ler_texto("Título: ")
    autor = ler_texto("Autor: ")
    isbn = ler_isbn(isbns_usados)
    genero = ler_genero()
    estado = ler_estado()
    preco = ler_numero("Preço: R$", "preco")
    quantidade = ler_numero("Quantidade: ", "quantidade")

    livro = {
        "codigo": proximo_codigo,
        "titulo": titulo,
        "autor": autor,
        "isbn": isbn,
        "genero": genero,
        "estado": estado,
        "preco": preco,
        "quantidade": quantidade,
    }

    codigo_seguinte = proximo_codigo + 1
    salvar_acervo(livros + [livro], codigo_seguinte)

    livros.append(livro)
    isbns_usados.add(isbn)
    print(f"Livro cadastrado com o código {proximo_codigo}.")
    return codigo_seguinte

def listar_acervo(livros):
    """Exibe a lista de livros cadastrados."""
    if not livros:
        print("Nenhum livro cadastrado.")
        return

    print("\n====ACERVOS DE LIVROS ====")
    print(f"{'Código':<8} {'Título':<25} {'Autor':<20} {'ISBN':<13} {'Gênero':<10} {'Estado':<10} {'Preço':<10} {'Qtd. Estoque':<15}")

    for livro in livros:
        titulo = formatar_titulo(livro["titulo"])
        preco = f"R$ {livro['preco']:.2f}".replace(".", ",")

        print(f"{livro['codigo']:<8} {titulo:<25} {livro['autor']:<20} {livro['isbn']:<13} {livro['genero']:<10} {livro['estado']:<10} {preco:<10} {livro['quantidade']:<15}")

def buscar_livro(livros):
    """Buscar livros pelo código ou por um trecho do título."""
    if not livros:
        print("Nenhum livro cadastrado.")
        return

    print("1 - Buscar por código")
    print("2 - Buscar por título")
    opcao = input("Escolha: ").strip()
    encontrados = []

    if opcao == "1":
        codigo = ler_numero("Código: ", "codigo")
        indice = buscar_indice(livros, codigo)

        if indice != -1:
            encontrados.append(livros[indice])

    elif opcao == "2":
        trecho = ler_texto("Trecho do título: ").casefold()
        encontrados = [
            livro for livro in livros
            if trecho in livro["titulo"].casefold()
        ]
    else:
        print("Opção inválida.")
        return

    if encontrados:
        listar_acervo(encontrados)
    else:
        print("Nenhum livro encontrado.")
