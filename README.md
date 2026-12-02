# Sebo-Encontro-dos-Rios

Sistema de gerenciamento de livros usados pelo terminal, desenvolvido para
a disciplina de Programação I da UNIFSA.

O sistema possui duas formas de utilização: pelo terminal
e por uma interface gráfica desenvolvida com Tkinter.

Permite cadastrar, listar, buscar, editar e excluir livros,
registrar vendas e consultar relatórios do acervo.
Ambas as interfaces utilizam as mesmas regras de negócio
e compartilham o mesmo arquivo JSON.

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
├── interface.py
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
| `interface.py` | Interface gráfica desenvolvida com Tkinter, responsável pela interação visual com o usuário. |
| `dados/acervo.json` | Cinco registros fictícios de exemplo. |

## Como executar

Requer Python 3, sem dependências externas. Abra um terminal na pasta do projeto e escolha uma das
formas de execução abaixo.


### Pelo terminal

```sh
python main.py
```

### Pela interface gráfica

```sh
python interface.py
```

Para verificar se o Tkinter está disponível no computador,
execute:

```sh
python -m tkinter
```

As duas formas de execução utilizam o mesmo arquivo de dados.
Recomenda-se não realizar operações nas duas interfaces
simultaneamente.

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

## Interface gráfica

Como funcionalidade bônus, foi desenvolvida uma interface
gráfica utilizando a biblioteca Tkinter.

A interface possui as mesmas funcionalidades disponíveis
no sistema pelo terminal, reutilizando as funções dos
módulos existentes.

### Características da interface

- Menu lateral com os botões de operações.
- Tabela de livros com barra de rolagem.
- Indicador de títulos cadastrados.
- Indicador de exemplares em estoque.
- Indicador do valor total do acervo.
- Atualização automática da tabela e dos indicadores.
- Formatação monetária no padrão brasileiro.
- Mensagens de confirmação, sucesso e erro.
- Cálculo automático do valor das vendas.
- Janelas de cadastro, busca, edição, venda e relatórios.

### Identificação visual do estoque

As linhas da tabela possuem cores diferentes de acordo
com a quantidade disponível:

- Branco ou verde-claro: estoque normal (3 ou mais unidades).
- Amarelo: estoque baixo (1 ou 2 unidades).
- Vermelho-claro: livro sem estoque.

A interface gráfica funciona independentemente do terminal,
mas compartilha as mesmas regras de negócio e o mesmo
arquivo de armazenamento.

## Armazenamento dos dados

O acervo é carregado automaticamente de `dados/acervo.json` ao iniciar.
O repositório inclui cinco registros fictícios de exemplo. Se o arquivo
não existir, o sistema avisa e começa com o acervo vazio.

Cada cadastro, edição, venda ou exclusão é salvo automaticamente nesse
arquivo. O próximo código também é salvo para impedir sua reutilização
após exclusões e reinícios. Ao abrir o programa novamente, as alterações
anteriores são carregadas.

## Erros encontrado durante o desenvolvimento

### KeyError no registro de vendas

Durante os testes da interface gráfica, ao informar uma
quantidade superior ao estoque disponível, o sistema
apresentava um erro do tipo KeyError.

O problema estava na função calcular_total_venda(),
localizada no arquivo crud.py.

### Código incorreto

```python
livro[quantidade]
```

### Causa do erro

A variável quantidade estava sendo utilizada como chave
do dicionário. Como essa variável armazenava um número
inteiro, o Python tentava acessar uma chave inexistente.

### Correção realizada

```python
livro["quantidade"]
```

A correção consistiu em utilizar a chave textual
"quantidade", que corresponde ao estoque do livro.

Após a correção, o sistema passou a apresentar a mensagem
de estoque insuficiente, impedindo a realização da venda.
