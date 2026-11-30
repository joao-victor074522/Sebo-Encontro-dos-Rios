"""Funções de formatação, cálculo e relatórios."""

from dados import GENEROS


def formatar_titulo(titulo):
    """Limita o título a 25 caracteres, incluindo as reticências."""
    if len(titulo) > 25:
        return titulo[:22] + "..."
    return titulo


def calcular_venda(preco, quantidade, estado):
    """Calcula a venda com desconto de 20% para o estado Regular."""
    total = preco * quantidade
    if estado == "Regular":
        total = total * 0.8

    return total


def livros_estoque_baixo(livros):
    """Retorna livros com duas unidades ou menos em estoque."""
    return [livro for livro in livros if livro["quantidade"] <= 2]


def contar_generos(livros):
    """Conta os títulos de cada gênero, incluindo gêneros sem livros."""
    contagem = {genero: 0 for genero in GENEROS}

    for livro in livros:
        genero = livro["genero"]
        contagem[genero] += 1
    return contagem


def calcular_valor_acervo(livros):
    """Soma o preço multiplicado pela quantidade de cada livro."""
    total = 0.0
    for livro in livros:
        total += livro["preco"] * livro["quantidade"]
    return total
