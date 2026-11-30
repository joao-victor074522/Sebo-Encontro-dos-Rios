"""Ponto de entrada do sistema; receberá o menu e o loop principal."""

import dados
from arquivo import carregar_acervo
from crud import listar_acervo


def main():
    """Apresenta o projeto enquanto o menu principal está pendente."""
    dados.livros, dados.proximo_codigo = carregar_acervo()
    dados.isbns_usados = {livros["isbn"] for livros in dados.livros}
    print(f"Livros carregados: {len(dados.livros)}")
    listar_acervo(dados.livros)
    print("Sebo Encontro dos Rios")
    print("Estrutura inicial organizada.")
    print("Próxima etapa: implementar o menu e as operações do acervo.")


if __name__ == "__main__":
    main()
