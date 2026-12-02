"""Leitura, validação de entradas e consulta do acervo."""

from math import isfinite

from arquivo import salvar_acervo
from dados import ESTADOS, GENEROS
from utils import (
    calcular_valor_acervo,
    calcular_venda,
    contar_generos,
    formatar_titulo,
    livros_estoque_baixo,
)


def ler_nome():
    """Solicita um nome com pelo menos nome e sobrenome."""
    while True:
        nome = input("Nome completo: ").strip()

        if len(nome.split()) >= 2:
            return nome
        print("Informe nome e sobrenome!")


def ler_texto(mensagem, atual=None):
    """Lê um texto preenchido ou mantém o atual ao pressionar Enter."""
    while True:
        texto = input(mensagem).strip()
        if texto == "" and atual is not None:
            return atual
        if texto != "":
            return texto
        print("O campo não pode ficar vazio!")


def ler_numero(mensagem, tipo, atual=None):
    """Lê um número válido ou mantém o valor atual ao pressionar Enter."""
    while True:
        try:
            entrada = input(mensagem).strip()
            if entrada == "" and atual is not None:
                return atual

            if tipo == "preco":
                numero = float(entrada)
                if isfinite(numero) and numero > 0:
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


def ler_isbn(isbns_usados, atual=None):
    """Lê um ISBN válido e único ou mantém o atual ao pressionar Enter."""
    # Correção: o nome consultado diferia do parâmetro e causava NameError.
    while True:
        isbn = input("ISBN do livro: ").strip()

        if isbn == "" and atual is not None:
            return atual

        if len(isbn) != 13:
            print("O ISBN deve possuir 13 dígitos!")
        elif not isbn.isdigit():
            print("O ISBN deve conter apenas números!")
        elif isbn in isbns_usados:
            print("ISBN já cadastrado!")
        else:
            return isbn


def ler_genero(atual=None):
    """Lê um gênero aceito ou mantém o atual ao pressionar Enter."""
    while True:
        print("\n==== GÊNEROS ====")

        for indice in range(len(GENEROS)):
            print(str(indice + 1) + " - " + GENEROS[indice])

        try:
            entrada = input("Escolha o gênero: ").strip()
            if entrada == "" and atual is not None:
                return atual

            opcao = int(entrada)
            if 1 <= opcao <= len(GENEROS):
                genero = GENEROS[opcao - 1]
                print("Gênero selecionado: " + genero)
                return genero
            print("Opção inválida! Tente novamente.")
        except ValueError:
            print("Digite uma opção válida!")


def ler_estado(atual=None):
    """Lê um estado de conservação ou mantém o atual ao pressionar Enter."""
    while True:
        print("\n==== ESTADOS DE CONSERVAÇÃO ====")

        for indice in range(len(ESTADOS)):
            print(str(indice + 1) + " - " + ESTADOS[indice])

        try:
            entrada = input("Escolha o estado: ").strip()
            if entrada == "" and atual is not None:
                return atual

            opcao = int(entrada)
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

def validar_dados(dados, isbns_usados):
    """Valida os dados do livro antes de cadastrá-lo."""
    titulo = dados["titulo"].strip()
    autor = dados["autor"].strip()
    isbn = dados["isbn"].strip()
    genero = dados["genero"]
    estado = dados["estado"]

    if titulo == "" or autor == "":
        raise ValueError("Título e autor são obrigatórios!")

    if len(isbn) != 13 or not isbn.isdigit():
        raise ValueError("ISBN deve ter 13 dígitos!")

    if isbn in isbns_usados:
        raise ValueError("ISBN já cadastrado!")

    if genero not in GENEROS:
        raise ValueError("Gênero inválido!")

    if estado not in ESTADOS:
        raise ValueError("Estado de conservação inválido!")

    preco = float(str(dados["preco"]).replace(",", "."))
    quantidade = int(str(dados["quantidade"]))

    if not isfinite(preco) or preco <= 0:
        raise ValueError("Preço deve ser maior que zero!")

    if quantidade < 0:
        raise ValueError("Quantidade não pode ser negativa!")

    return {
        "titulo": titulo,
        "autor": autor,
        "isbn": isbn,
        "genero": genero,
        "estado": estado,
        "preco": preco,
        "quantidade": quantidade,
    }

def cadastrar_registro(livros, isbns_usados, proximo_codigo, dados):
    """Valida, cadastra e salva um livro no acervo."""

    livro = validar_dados(dados, isbns_usados)
    livro["codigo"] = proximo_codigo

    codigo_seguinte = proximo_codigo + 1

    salvar_acervo(livros + [livro], codigo_seguinte)

    livros.append(livro)
    isbns_usados.add(livro["isbn"])

    return codigo_seguinte

def cadastrar_livros(livros, isbns_usados, proximo_codigo):
    """Cadastra um livro e retorna o próximo código."""
    titulo = ler_texto("Título: ")
    autor = ler_texto("Autor: ")
    isbn = ler_isbn(isbns_usados)
    genero = ler_genero()
    estado = ler_estado()
    preco = ler_numero("Preço: R$", "preco")
    quantidade = ler_numero("Quantidade: ", "quantidade")

    dados = {
        "titulo": titulo,
        "autor": autor,
        "isbn": isbn,
        "genero": genero,
        "estado": estado,
        "preco": preco,
        "quantidade": quantidade,
    }

    codigo_seguinte = cadastrar_registro(
        livros, isbns_usados, proximo_codigo, dados
    )

    print(f"Livro cadastrado com o código {proximo_codigo}.")

    return codigo_seguinte


def listar_acervo(livros):
    """Exibe a lista de livros cadastrados."""
    if not livros:
        print("Nenhum livro cadastrado.")
        return

    largura_autor = max(20, max(len(livro["autor"]) for livro in livros))
    print("\n====ACERVOS DE LIVROS ====")
    print(
        f"{'Código':<8} {'Título':<25} {'Autor':<{largura_autor}} "
        f"{'ISBN':<13} {'Gênero':<10} {'Estado':<10} {'Preço':<10} "
        f"{'Qtd. Estoque':<15}"
    )

    for livro in livros:
        titulo = formatar_titulo(livro["titulo"])
        preco = f"R$ {livro['preco']:.2f}".replace(".", ",")

        print(
            f"{livro['codigo']:<8} {titulo:<25} "
            f"{livro['autor']:<{largura_autor}} {livro['isbn']:<13} "
            f"{livro['genero']:<10} {livro['estado']:<10} {preco:<10} "
            f"{livro['quantidade']:<15}"
        )

def consultar_livros(livros, tipo, consulta):
    """ Retorna os livros encontrados por código ou título."""
    encontrados = []

    if tipo == "codigo":
        codigo = int(consulta)
        indice = buscar_indice(livros, codigo)

        if indice != -1:
            encontrados.append(livros[indice])

    elif tipo == "titulo":
        trecho = consulta.casefold()
        encontrados = [
            livro for livro in livros
            if trecho in livro["titulo"].casefold()
        ]
    return encontrados

def buscar_livro(livros):
    """Busca livros pelo código ou por um trecho do título."""
    if not livros:
        print("Nenhum livro cadastrado.")
        return

    print("1 - Buscar por código")
    print("2 - Buscar por título")
    opcao = input("Escolha: ").strip()

    if opcao == "1":
        codigo = ler_numero("Código: ", "codigo")

        encontrados = consultar_livros(livros, "codigo", codigo)
    elif opcao == "2":
        titulo = ler_texto("Trecho do título: ")
        encontrados = consultar_livros(livros, "titulo", titulo)
    else:
        print("Opção inválida.")
        return

    if encontrados:
        listar_acervo(encontrados)
    else:
        print("Nenhum livro encontrado.")

def editar_registro(livros, isbns_usados, proximo_codigo, codigo, dados):
    # Valida, edita e salva um livro no acervo.
    indice = buscar_indice(livros, codigo)

    if indice == -1:
        raise ValueError("Livro não encontrado.")

    isbn_atual = livros[indice]["isbn"]
    outros_isbns = isbns_usados - {isbn_atual}

    livro_editado = validar_dados(dados, outros_isbns)
    livro_editado["codigo"] = codigo

    livros_atualizados = livros.copy()
    livros_atualizados[indice] = livro_editado

    salvar_acervo(livros_atualizados, proximo_codigo)

    livros[indice] = livro_editado
    isbns_usados.discard(isbn_atual)
    isbns_usados.add(livro_editado["isbn"])

def editar_livro(livros, isbns_usados, proximo_codigo):
    """Edita um livro pelo código e salva o acervo."""
    codigo = ler_numero("Código do livro: ", "codigo")
    indice = buscar_indice(livros, codigo)

    if indice == -1:
        print("Livro não encontrado.")
        return

    livro_atual = livros[indice]
    listar_acervo([livro_atual])
    print("Pressione Enter para manter o valor atual.")

    isbn_atual = livro_atual["isbn"]
    outros_isbns = isbns_usados - {isbn_atual}
    livro_editado = livro_atual.copy()

    livro_editado["titulo"] = ler_texto(
        f"Título [{livro_atual['titulo']}]: ",
        atual=livro_atual["titulo"],
    )
    livro_editado["autor"] = ler_texto("Autor: ", atual=livro_atual["autor"])
    livro_editado["isbn"] = ler_isbn(outros_isbns, atual=isbn_atual)
    livro_editado["genero"] = ler_genero(atual=livro_atual["genero"])
    livro_editado["estado"] = ler_estado(atual=livro_atual["estado"])
    livro_editado["preco"] = ler_numero(
        "Preço: R$ ", "preco", atual=livro_atual["preco"]
    )
    livro_editado["quantidade"] = ler_numero(
        "Quantidade: ", "quantidade", atual=livro_atual["quantidade"]
    )

    editar_registro(livros, isbns_usados, proximo_codigo, codigo, livro_editado)
    print("Livro atualizado com sucesso.")

def calcular_total_venda(livro, quantidade):
    """ Valida a quantidade e calcula o total da venda."""

    if quantidade <= 0:
        raise ValueError(
            "A quantidade vendida deve ser maior que zero"
        )

    if quantidade > livro["quantidade"]:
        raise ValueError(
            f"Estoque insuficiente. Disponível: {livro['quantidade']}."
        )

    try:
        total = calcular_venda(livro["preco"], quantidade, livro["estado"])
    except OverflowError:
        raise ValueError("Valor da venda inválido.")

    if not isfinite(total):
        raise ValueError("Valor da venda inválido.")

    return total

def registrar_venda_registro(livros, proximo_codigo, codigo, quantidade):
    """ Registra uma venda e salva o estoque."""

    indice = buscar_indice(livros, codigo)
    if indice == -1:
        raise ValueError("Livro não encontrado!")

    livro = livros[indice]
    total = calcular_total_venda(livro, quantidade)

    livro_atualizado = livro.copy()
    livro_atualizado["quantidade"] -= quantidade

    acervo_atualizado = livros.copy()
    acervo_atualizado[indice] = livro_atualizado

    salvar_acervo(acervo_atualizado, proximo_codigo)
    livros[indice] = livro_atualizado

    return total

def registrar_venda(livros, proximo_codigo):
    """Registra a venda, atualiza o estoque e mostra o total."""
    codigo = ler_numero("Código do livro: ", "codigo")
    indice = buscar_indice(livros, codigo)

    if indice == -1:
        print("Livro não encontrado.")
        return

    quantidade = ler_numero("Quantidade vendida: ", "quantidade")
    try:
        total = registrar_venda_registro(livros, proximo_codigo, codigo, quantidade)
    except (ValueError, OSError) as erro:
        print(str(erro))
        return

    valor_formatado = f"{total:.2f}".replace(".", ",")
    print(f"Venda registrada. Total: R$ {valor_formatado}.")

def excluir_registro(livros, isbns_usados, proximo_codigo, codigo):
    """Remove um livro e salva o acervo atualizado."""

    indice = buscar_indice(livros, codigo)
    if indice == -1:
        raise ValueError("Livro não encontrado!")

    livro = livros[indice]

    acervo_atualizado = livros.copy()
    acervo_atualizado.pop(indice)

    salvar_acervo(acervo_atualizado, proximo_codigo)

    livros.pop(indice)
    isbns_usados.discard(livro["isbn"])

def excluir_livro(livros, isbns_usados, proximo_codigo):
    """Exclui um livro pelo código após confirmar com o usuário."""
    codigo = ler_numero("Código do livro: ", "codigo")
    indice = buscar_indice(livros, codigo)

    if indice == -1:
        print("Livro não encontrado.")
        return

    livro = livros[indice]
    print(f"Livro selecionado: {livro['titulo']}")

    while True:
        confirmacao = input("Confirma a exclusão? (S/N): ").strip().upper()
        if confirmacao in ("S", "N"):
            break
        print("Digite S ou N.")

    if confirmacao == "N":
        print("Exclusão cancelada.")
        return

    excluir_registro(livros, isbns_usados, proximo_codigo, codigo)
    print("Livro excluido.")

def exibir_relatorios(livros):
    """Exibe os relatórios de estoque, gêneros e valor do acervo."""
    print("\n=== Livros com estoque baixo ===")
    estoque_baixo = livros_estoque_baixo(livros)

    if estoque_baixo:
        listar_acervo(estoque_baixo)
    else:
        print("Nenhum livro com estoque baixo.")

    print("\n=== Títulos por gênero ===")
    contagem = contar_generos(livros)
    for genero, quantidade in contagem.items():
        print(f"{genero}: {quantidade}")

    print("\n=== Valor total do acervo ===")
    try:
        total = calcular_valor_acervo(livros)
    except OverflowError:
        total = None

    if total is None or not isfinite(total):
        print("Não foi possível calcular um valor total válido para o acervo.")
        return

    valor_formatado = f"{total:.2f}".replace(".", ",")
    print(f"Valor total: R$ {valor_formatado}")
