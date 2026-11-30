# Sebo-Encontro-dos-Rios

Sistema de gerenciamento de livros usados pelo terminal, desenvolvido para
a disciplina de Programação I da UNIFSA. Permite cadastrar, listar, buscar,
editar e excluir livros, registrar vendas e consultar relatórios do acervo.

## Integrantes

- Arthur Barçante.
- João Victor.

## Estrutura do projeto

```text
Sebo-Encontro-dos-Rios/
├── main.py
├── crud.py
├── utils.py
├── arquivo.py
├── dados.py
├── dados/
│   └── acervo.json
├── README.md
└── .gitignore
```

| Arquivo | Responsabilidade |
| --- | --- |
| `main.py` | Carregamento inicial, menu principal e controle da execução. |
| `crud.py` | Validações, cadastro, listagem, busca, edição, venda, exclusão e exibição de relatórios. |
| `utils.py` | Formatação de títulos, cálculos e funções de relatório. |
| `arquivo.py` | Leitura e gravação do acervo e do próximo código em JSON. |
| `dados.py` | Tuplas de gêneros e estados, lista de livros e set de ISBNs. |
| `dados/acervo.json` | Cinco registros fictícios de exemplo. |

## Como executar

Requer Python 3, sem dependências externas. Abra um terminal na pasta do
projeto e execute o comando abaixo.

```sh
python main.py
```

## Menu principal

1. Cadastrar livro.
2. Listar acervo.
3. Buscar livro.
4. Editar livro.
5. Registrar venda.
6. Excluir livro.
7. Relatórios.
8. Sair.

O menu reaparece após cada operação. Uma opção inválida exibe uma mensagem
e permite tentar novamente. A opção 8 encerra o programa com uma despedida.

A busca aceita o código ou um trecho do título, sem diferenciar maiúsculas
e minúsculas. Na edição, pressione Enter para manter o valor atual de um
campo. Na exclusão, use `S` para confirmar e liberar o ISBN ou `N` para
cancelar.

As vendas respeitam a quantidade disponível e aplicam 20% de desconto aos
livros em estado Regular. Os relatórios mostram livros com até duas
unidades, quantidade de títulos por gênero e valor total do estoque.

## Armazenamento dos dados

O acervo é carregado automaticamente de `dados/acervo.json` ao iniciar.
O repositório inclui cinco registros fictícios de exemplo. Se o arquivo
não existir, o sistema avisa e começa com o acervo vazio.

Cada cadastro, edição, venda ou exclusão é salvo automaticamente nesse
arquivo. O próximo código também é salvo para impedir sua reutilização
após exclusões e reinícios. Ao abrir o programa novamente, as alterações
anteriores são carregadas.
