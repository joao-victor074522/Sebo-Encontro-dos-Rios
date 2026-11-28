import json
from pathlib import Path

ACERVO_PATH = Path(__file__).resolve().parent / "dados" / "acervo.json"

def carregar_acervo():
    """Carrega o acervo do arquivo JSON, retornando uma lista de livros."""

    try:
        with open(ACERVO_PATH, "r", encoding="utf-8") as f:
            acervo = json.load(f)
            if isinstance(acervo, list):
                    codigos = [livro["codigo"] for livro in acervo]
                    proximo_codigo = max(codigos, default=0) + 1
                    return acervo, proximo_codigo
            return acervo["livros"], acervo["proximo_codigo"]
    except FileNotFoundError:
        print ("Arquivo não encontrado.")
        return [], 1

def salvar_acervo(livros, proximo_codigo):
    """Salva o acervo no JSON."""
    acervo = {"livros": livros, "proximo_codigo": proximo_codigo}
    with open(ACERVO_PATH, "w", encoding="utf-8") as f:
        json.dump(acervo, f, indent=4, ensure_ascii=False)
