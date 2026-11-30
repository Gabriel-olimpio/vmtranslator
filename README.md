# VMTranslator — Tradutor VM para Assembly Hack

Implementação em **Python** do tradutor da linguagem **VM** para **Assembly Hack**, desenvolvido para a disciplina de **Compiladores**, com base nos **Projects 07 e 08 do nand2tetris**.

O projeto recebe um arquivo `.vm` ou um diretório de arquivos `.vm` e gera um **único arquivo `.asm`** compatível com o **CPU Emulator** do nand2tetris. A implementação foi desenvolvida em duas etapas, preservando as funcionalidades da Parte 1 ao adicionar os comandos da Parte 2.

> **Resultado da validação:** **11 de 11 testes oficiais aprovados** no CPU Emulator (5 do Project 07 e 6 do Project 08) e **19 testes automatizados em Python aprovados**. As capturas dos testes oficiais estão disponíveis em [`docs/evidencias/`](docs/evidencias/).

## Integrantes

| Integrante | Matrícula |
| --- | --- |
| **[Nome completo do integrante 1]** | **[Matrícula 1]** |
| **[Nome completo do integrante 2]** | **[Matrícula 2]** |

> **Antes da entrega:** preencher os nomes completos e as matrículas dos dois integrantes. Esses dados não foram confirmados para este repositório.

## Tecnologias

- **Linguagem:** Python **3.14.4** (versão utilizada nas verificações locais).
- **Bibliotecas:** somente a biblioteca padrão do Python; não é necessário instalar dependências externas.
- **Testes automatizados:** `unittest`.
- **Validação funcional:** **CPU Emulator 2.5** do nand2tetris.
- **Versionamento:** Git e GitHub.

## Funcionalidades implementadas

| Componente | Responsabilidade |
| --- | --- |
| `parser.py` | Lê comandos VM, ignora linhas vazias/comentários, identifica o tipo do comando e extrai argumentos. Também valida comandos, segmentos e índices. |
| `codewriter.py` | Traduz os comandos VM para instruções Assembly Hack, incluindo pilha, memória, saltos, funções, chamadas e retornos. |
| `main.py` | Recebe um arquivo ou diretório, coordena a tradução e gera o `.asm` no destino correto. |
| `tests/` | Contém testes automatizados para o Parser, o CodeWriter e a integração da tradução. |

**Parte 1 — Project 07**

- Comandos aritméticos e lógicos: `add`, `sub`, `neg`, `eq`, `gt`, `lt`, `and`, `or`, `not`.
- Comandos `push` e `pop` nos segmentos `constant`, `local`, `argument`, `this`, `that`, `temp`, `pointer` e `static`, respeitando os comandos válidos para cada segmento.
- Símbolos `static` identificados pelo nome do arquivo VM.

**Parte 2 — Project 08**

- Controle de fluxo: `label`, `goto`, `if-goto`.
- Funções: `function`, `call`, `return`.
- Gerenciamento do frame de chamadas e do endereço de retorno.
- Tradução de diretórios com múltiplos arquivos `.vm`.
- **Bootstrap condicional:** inicialização da pilha e chamada a `Sys.init` quando a entrada é um diretório contendo `Sys.vm`.

**Tratamento de erros:** o Parser rejeita comandos e argumentos inválidos, incluindo índices inadequados para `pointer` e `temp`. A tradução usa um arquivo temporário (`.asm.tmp`), de modo que um erro não substitua o `.asm` existente por uma saída parcial.

## Organização do repositório

```text
vmtranslator/
├── main.py
├── parser.py
├── codewriter.py
├── tests/
│   ├── __init__.py
│   ├── test_parser.py
│   ├── test_codewriter.py
│   ├── test_main.py
│   └── test_saida_incompleta.py
├── docs/
│   ├── validacao-parte1.md
│   └── evidencias/
│       ├── 07-simple-add.png
│       ├── ...
│       └── 08-statics-test.webp
├── .gitignore
└── README.md
```

A pasta `docs/evidencias/` reúne os **11 prints reais** do CPU Emulator, com o resultado final de cada teste.

## Como executar

### 1. Obter o projeto

```bash
git clone https://github.com/Gabriel-olimpio/vmtranslator.git
cd vmtranslator
python3 --version
```

Não há etapa de compilação ou instalação de pacotes: o programa é executado diretamente pelo Python.

### 2. Traduzir um arquivo `.vm`

```bash
python3 main.py /caminho/para/BasicLoop.vm
```

Gera `/caminho/para/BasicLoop.asm`, na **mesma pasta** do arquivo VM.

### 3. Traduzir um diretório

```bash
python3 main.py /caminho/para/FibonacciElement
```

Lê os arquivos `.vm` diretamente nessa pasta e gera `/caminho/para/FibonacciElement/FibonacciElement.asm`. Se houver um `Sys.vm` no diretório, o programa inclui o bootstrap.

> Para executar um teste oficial, o arquivo `.asm` gerado deve ficar junto do respectivo script `.tst`.

## Como executar os testes automatizados

Na raiz do repositório:

```bash
python3 -m unittest discover -s tests -t . -v
```

**Resultado obtido na validação local: 19 testes aprovados.** Esses testes verificam comportamentos específicos do Parser, do CodeWriter e da integração entre módulos, incluindo entradas inválidas e preservação da saída anterior em caso de erro.

Os testes unitários **complementam**, mas não substituem, a execução dos programas oficiais no CPU Emulator.

## Testes oficiais — CPU Emulator

Para cada teste: (1) traduzir o arquivo `.vm` ou diretório; (2) abrir o script `.tst` correspondente em **File → Load Script** no CPU Emulator; (3) executar **Run**. O resultado é considerado aprovado quando aparece a mensagem:

```text
End of script - Comparison ended successfully
```

Isso indica que os valores produzidos pela execução do `.asm` **coincidiram com os valores esperados** definidos pelo teste oficial (`.cmp`). Não é apenas uma confirmação de que o arquivo abriu ou compilou.

### Project 07 — Acesso à memória e operações aritméticas

| Teste | O que verifica | Resultado | Print |
| --- | --- | :---: | --- |
| **SimpleAdd** | `push constant` e soma com `add`. | ✅ Aprovado | [Ver evidência](docs/evidencias/07-simple-add.png) |
| **StackTest** | Operações aritméticas, lógicas e comparações. | ✅ Aprovado | [Ver evidência](docs/evidencias/07-stack-test.png) |
| **BasicTest** | Manipulação da pilha e segmentos `local`, `argument`, `this`, `that` e `temp`. | ✅ Aprovado | [Ver evidência](docs/evidencias/07-basic-test.png) |
| **PointerTest** | Uso de `pointer` para acessar `THIS` e `THAT`. | ✅ Aprovado | [Ver evidência](docs/evidencias/07-pointer-test.png) |
| **StaticTest** | Leitura e escrita de variáveis do segmento `static`. | ✅ Aprovado | [Ver evidência](docs/evidencias/07-static-test.png) |

<details>
<summary><strong>Ver os 5 prints do Project 07</strong></summary>

#### SimpleAdd

![SimpleAdd aprovado no CPU Emulator](docs/evidencias/07-simple-add.png)

**O que significa:** o Assembly gerado executou corretamente o empilhamento de constantes e a operação de soma.

#### StackTest

![StackTest aprovado no CPU Emulator](docs/evidencias/07-stack-test.png)

**O que significa:** as operações aritméticas, lógicas e de comparação produziram os valores esperados na pilha.

#### BasicTest

![BasicTest aprovado no CPU Emulator](docs/evidencias/07-basic-test.png)

**O que significa:** o acesso aos segmentos de memória e a manipulação da pilha coincidiram com os resultados oficiais.

#### PointerTest

![PointerTest aprovado no CPU Emulator](docs/evidencias/07-pointer-test.png)

**O que significa:** o tradutor manipulou corretamente os ponteiros `THIS` e `THAT`.

#### StaticTest

![StaticTest aprovado no CPU Emulator](docs/evidencias/07-static-test.png)

**O que significa:** a tradução das operações sobre o segmento `static` passou na comparação oficial.

</details>

### Project 08 — Controle de fluxo e funções

| Teste | O que verifica | Resultado | Print |
| --- | --- | :---: | --- |
| **BasicLoop** | Rótulos, desvio condicional e repetição. | ✅ Aprovado | [Ver evidência](docs/evidencias/08-basic-loop.png) |
| **FibonacciSeries** | Saltos, laços e escrita de uma sequência em memória. | ✅ Aprovado | [Ver evidência](docs/evidencias/08-fibonacci-series.png) |
| **SimpleFunction** | Declaração de função, variáveis locais e `return`. | ✅ Aprovado | [Ver evidência](docs/evidencias/08-simple-function.webp) |
| **NestedCall** | Chamadas aninhadas, restauração de frame e retorno. | ✅ Aprovado | [Ver evidência](docs/evidencias/08-nested-call.webp) |
| **FibonacciElement** | Recursão, bootstrap e tradução de múltiplos arquivos. | ✅ Aprovado | [Ver evidência](docs/evidencias/08-fibonacci-element.webp) |
| **StaticsTest** | Variáveis `static` independentes por arquivo e bootstrap. | ✅ Aprovado | [Ver evidência](docs/evidencias/08-statics-test.webp) |

<details>
<summary><strong>Ver os 6 prints do Project 08</strong></summary>

#### BasicLoop

![BasicLoop aprovado no CPU Emulator](docs/evidencias/08-basic-loop.png)

**O que significa:** os comandos de fluxo produziram a repetição e o resultado numérico esperado.

#### FibonacciSeries

![FibonacciSeries aprovado no CPU Emulator](docs/evidencias/08-fibonacci-series.png)

**O que significa:** os saltos e acessos à memória permitiram gerar corretamente a sequência de Fibonacci prevista no teste.

#### SimpleFunction

![SimpleFunction aprovado no CPU Emulator](docs/evidencias/08-simple-function.webp)

**O que significa:** a função inicializou variáveis locais e retornou com o estado esperado.

#### NestedCall

![NestedCall aprovado no CPU Emulator](docs/evidencias/08-nested-call.webp)

**O que significa:** o mecanismo de chamada e retorno preservou e restaurou os dados necessários entre funções aninhadas.

#### FibonacciElement

![FibonacciElement aprovado no CPU Emulator](docs/evidencias/08-fibonacci-element.webp)

**O que significa:** a tradução entre arquivos, as chamadas recursivas e a inicialização de `Sys.init` passaram no teste.

#### StaticsTest

![StaticsTest aprovado no CPU Emulator](docs/evidencias/08-statics-test.webp)

**O que significa:** as variáveis estáticas de `Class1.vm` e `Class2.vm` permaneceram separadas, com a inicialização esperada.

</details>

**Resumo:** 5/5 testes do Project 07 e 6/6 testes do Project 08 aprovados (**11/11**).

## Versionamento

O desenvolvimento foi dividido nas duas etapas previstas no enunciado. A tag **`parte1`** identifica a versão concluída do Project 07. Os commits registram a evolução do projeto e as correções posteriores.

Para consultar o histórico:

```bash
git log --oneline --decorate
git tag -l
```

## Vídeo de demonstração

**[INSERIR AQUI O LINK PÚBLICO OU NÃO LISTADO DO VÍDEO]**

O vídeo final deve ter aproximadamente 10 minutos, com a participação dos dois integrantes, demonstrando: arquitetura (`Parser`, `CodeWriter` e `Main`), um exemplo da Parte 1, a implementação de `call`/`return` e o frame da pilha, um teste da Parte 2 no CPU Emulator, o histórico de commits/tag `parte1` e as dificuldades encontradas.

> **Pendente antes da entrega:** inserir um link acessível sem login e confirmar os dados da seção **Integrantes**.

## Referências

- [Especificações da atividade — Prof. Sérgio Costa](https://profsergiocosta.notion.site/VMTranslator-Tradutor-VM-Assembly-Hack-40fcce97509380ffa523e16e8963d843)
- [Nand2Tetris — site oficial](https://www.nand2tetris.org/)
- *The Elements of Computing Systems*, capítulos 7 e 8 (Projects 07 e 08).
