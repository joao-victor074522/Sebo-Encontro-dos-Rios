"""Ponto de entrada e menu principal do Sebo Encontro dos Rios."""

import dados
from arquivo import carregar_acervo
from crud import (
    buscar_livro,
    cadastrar_livros,
    editar_livro,
    excluir_livro,
    exibir_relatorios,
    listar_acervo,
    registrar_venda,
)


def main():
    """Carrega o acervo e atende às opções do menu até o usuário sair."""
    dados.livros, dados.proximo_codigo = carregar_acervo()
    dados.isbns_usados = {livro["isbn"] for livro in dados.livros}
    print(f"Livros carregados: {len(dados.livros)}")

    while True:
        print(
            "\n=== Sebo Encontro dos Rios ===\n"
            "1 - Cadastrar livro\n"
            "2 - Listar acervo\n"
            "3 - Buscar livro\n"
            "4 - Editar livro\n"
            "5 - Registrar venda\n"
            "6 - Excluir livro\n"
            "7 - Relatórios\n"
            "8 - Sair"
        )
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            dados.proximo_codigo = cadastrar_livros(
                dados.livros, dados.isbns_usados, dados.proximo_codigo
            )
        elif opcao == "2":
            listar_acervo(dados.livros)
        elif opcao == "3":
            buscar_livro(dados.livros)
        elif opcao == "4":
            editar_livro(
                dados.livros, dados.isbns_usados, dados.proximo_codigo
            )
        elif opcao == "5":
            registrar_venda(dados.livros, dados.proximo_codigo)
        elif opcao == "6":
            excluir_livro(
                dados.livros, dados.isbns_usados, dados.proximo_codigo
            )
        elif opcao == "7":
            exibir_relatorios(dados.livros)
        elif opcao == "8":
            print("Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
