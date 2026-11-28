"""Constantes e estruturas iniciais do acervo em memória."""

GENEROS = (
    "Romance",
    "Ficção",
    "Cordel",
    "Poesia",
    "Didático",
    "Infantil",
    "Biografia",
    "Outros",
)

ESTADOS = ("Ótimo", "Bom", "Regular")

# Estas coleções receberão os dados quando o carregamento for implementado.
livros = []
isbns_usados = set()
