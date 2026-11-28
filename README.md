# Sebo-Encontro-dos-Rios

Projeto de um sistema de gerenciamento de livros usados pelo terminal,
desenvolvido para a disciplina de Programação I da UNIFSA.

## Integrantes

- Integrante 1: Arthur Barçante.
- Integrante 2: João Victor.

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
| `main.py` | Ponto de entrada; receberá o menu e o loop principal. |
| `crud.py` | Leitura e validação de entradas e busca de livro por código. |
| `utils.py` | Formatação de títulos, cálculos e funções de relatório. |
| `arquivo.py` | Reservado para carregar e salvar o acervo em JSON. |
| `dados.py` | Tuplas de gêneros e estados, lista de livros e set de ISBNs. |
| `dados/acervo.json` | Cinco registros fictícios de exemplo. |

A pasta `dados/` guarda o JSON e não é um pacote Python.
O módulo `dados.py` guarda as constantes e as coleções iniciais em memória.

## Como executar

Requer Python 3, sem dependências externas. Abra um terminal na pasta do
projeto e execute:

```sh
python main.py
```

Nesta etapa, o programa apresenta apenas a mensagem inicial. O menu,
as operações CRUD, os relatórios na tela e a leitura/gravação do JSON
serão implementados nas próximas etapas. As coleções de `dados.py`
começam vazias; os exemplos ainda não são carregados automaticamente.

## Funções já disponíveis

- Em `crud.py`, leitura e validação de nome, texto, número, ISBN, gênero e estado, além da busca do índice de um livro.
- Em `utils.py`, formatação de títulos e as funções abaixo.
- `calcular_venda`: aplica 20% de desconto para livros em estado Regular.
- `livros_estoque_baixo`: filtra livros com até duas unidades em estoque.
- `contar_generos`: conta títulos por gênero.
- `calcular_valor_acervo`: soma preço × quantidade do estoque.

Ao separar o código, foram corrigidos o retorno das quantidades/códigos
válidos e o nome do parâmetro usado na verificação de ISBN duplicado.
