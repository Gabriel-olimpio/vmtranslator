# Validação da Parte 1 — VMTranslator (Project 07)

## Resumo

A Parte 1 do VMTranslator implementa os comandos aritméticos e lógicos e o acesso à memória com `push` e `pop`. Os arquivos Assembly foram gerados pelo nosso tradutor e executados com os scripts oficiais do nand2tetris no **CPU Emulator**.

| Teste oficial | Resultado |
| --- | --- |
| `StackArithmetic/SimpleAdd` | Aprovado |
| `StackArithmetic/StackTest` | Aprovado |
| `MemoryAccess/BasicTest` | Aprovado |
| `MemoryAccess/PointerTest` | Aprovado |
| `MemoryAccess/StaticTest` | Aprovado |

**Resultado: 5 de 5 testes oficiais aprovados.** Todos apresentaram a mensagem `End of script - Comparison ended successfully`.

## Testes automatizados

Os testes foram implementados com `unittest` (biblioteca padrão do Python):

| Arquivo | Testes aprovados |
| --- | ---: |
| `tests/test_parser.py` | 4 |
| `tests/test_codewriter.py` | 5 |
| `tests/test_main.py` | 4 |
| **Total** | **13** |

Para executá-los na raiz do projeto:

```bash
python3 -m unittest discover -s tests -t . -v
```

**Evidência — 13 testes aprovados:**

![Terminal mostrando 13 testes automatizados aprovados](evidencias/parte1/testes-unitarios.png)

## Evidências dos testes oficiais no CPU Emulator

As capturas abaixo foram registradas durante a execução dos testes oficiais. Em cada imagem é possível identificar a mensagem de comparação bem-sucedida na parte inferior do emulador.

### 1. SimpleAdd — empilhamento e soma

![CPU Emulator: SimpleAdd aprovado](evidencias/parte1/simpleadd.png)

### 2. StackTest — operações aritméticas e lógicas

![CPU Emulator: StackTest aprovado](evidencias/parte1/stacktest.png)

### 3. BasicTest — acesso aos segmentos de memória

![CPU Emulator: BasicTest aprovado](evidencias/parte1/basictest.png)

### 4. PointerTest — pointer, this e that

![CPU Emulator: PointerTest aprovado](evidencias/parte1/pointertest.png)

### 5. StaticTest — segmento static

![CPU Emulator: StaticTest aprovado](evidencias/parte1/statictest.png)

## Conclusão

A implementação da Parte 1 foi validada pelos **13 testes automatizados** e pelos **cinco testes oficiais do Project 07** no CPU Emulator. Essa é a base que será estendida na Parte 2, dedicada ao controle de fluxo, funções, chamadas, retornos e bootstrap.
