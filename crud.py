"""Leitura, validação de entradas e consulta do acervo."""

from dados import ESTADOS, GENEROS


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

