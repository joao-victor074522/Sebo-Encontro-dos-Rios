"""Leitura e gravação do acervo em JSON."""

import json
from pathlib import Path

ACERVO_PATH = Path(__file__).resolve().parent / "dados" / "acervo.json"


def carregar_acervo():
    """Retorna a lista de livros e o próximo código disponível."""
    try:
        with open(ACERVO_PATH, "r", encoding="utf-8") as f:
            acervo = json.load(f)
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        return [], 1

    if isinstance(acervo, list):
        codigos = [livro["codigo"] for livro in acervo]
        proximo_codigo = max(codigos, default=0) + 1
        return acervo, proximo_codigo

    return acervo["livros"], acervo["proximo_codigo"]


def salvar_acervo(livros, proximo_codigo):
    """Salva os livros e o próximo código no arquivo JSON."""
    acervo = {"livros": livros, "proximo_codigo": proximo_codigo}
    with open(ACERVO_PATH, "w", encoding="utf-8") as f:
        json.dump(acervo, f, indent=4, ensure_ascii=False)
