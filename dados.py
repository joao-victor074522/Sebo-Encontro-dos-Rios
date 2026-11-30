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

# O programa preenche estas coleções ao carregar o acervo.
livros = []
isbns_usados = set()
