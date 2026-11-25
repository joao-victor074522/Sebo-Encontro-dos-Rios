GENEROS = (
    "Romance", "Ficção", "Cordel", "Poesia", "Didático",
    "Infantil", "Biografia", "Outros"
)

ESTADOS = ("Ótimo", "Bom", "Regular")

def ler_nome():
    # Solicita um nome completo válido:

    while True:
        nome = input("Nome completo: ").strip()

        if len(nome.split()) >=2:
            return nome
        else:
            print("Informe nome e sobrenome!")

def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()

        if texto != "":
            return texto
        else:
            print("O campo não pode ficar vazio!")

        # Verificar se o texto não está vazio.
        # Se for válido, retorna o texto.

def ler_numero(mensagem, tipo):
    # Solicita e valida uma entrada numérica.

    while True:
        try:
            entrada = input(mensagem)
            if tipo == "preco":
                numero = float(entrada)

                if numero > 0:
                    return numero

            elif tipo == "quantidade":
                numero = int(entrada)

                # Verifica se a quantidade é maior ou igual a zero.
            
            elif tipo == "codigo":
                numero = int(entrada)

                # Veridica se o código é maior que zero.
            
            else:
                print("Valor inválido! Tente novamente.")
        except ValueError:
            print("Digite um número válido!")

def ler_isbn(isbns_usado):
    # Solicita e valida o ISBN do livro.
    
    while True:
        isbn = input("ISBN do livro: ").strip()

        if len(isbn) != 13:
            print("O ISBN deve possuir 13 dígitos!")
        elif not isbn.isdigit():
            print("O ISBN deve conter apenas números!")
        elif isbn in isbn_usados:
            print("ISBN já cadastrado!")
        else:
            return isbn

def ler_genero():
    # Solicita a escolha do gênero do livro.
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
            else:
                print("Opção inválida! Tente novamente.")
        except ValueError:
            print("Digite uma opção válida!")

def ler_estado():
    # Solicita o estado de conservação do livro.
    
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
            else:
                print("Opção inválida! Tente novamente.")
        except ValueError:
            print("Digite uma opção válida!")

def buscar_indice(livro, codigo):
    # Busca um livro por um código e retorna sua posição.

    for indice in range(len(livro)):
        if livro[indice]["codigo"] == codigo:
            return indice
    return -1

def formatar_titulo(titulo):
    # Limita a exibição do título a 25 caracteres.

    if len(titulo) > 25:
        return titulo[:22] + "..."
    else:
        return titulo

