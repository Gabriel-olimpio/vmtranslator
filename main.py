import sys
from pathlib import Path

from codewriter import CodeWriter
from parser import Parser


def main():

    if len(sys.argv) != 2:
        print("uso: python main.py <arquivo.vm>")
        sys.exit(1)
    entrada = Path(sys.argv[1])

    if entrada.suffix != ".vm":
        print("Erro: o arquivo de entrada deve ser .vm")
        sys.exit(1)

    saida = entrada.with_suffix(".asm")


    p = Parser(entrada)
    w = CodeWriter(saida)
    w.set_file_name(entrada.stem)

    while p.has_more_commands():
        p.advance()
        tipo = p.command_type()

        if tipo == "C_PUSH":
            w.write_push(p.arg1(), p.arg2())
        elif tipo == "C_POP":
            w.write_pop(p.arg1(), p.arg2())
        elif tipo == "C_ARITHMETIC":
            w.write_arithmetic(p.arg1())
        elif tipo == "C_LABEL":
            w.write_label(p.arg1())
        elif tipo == "C_GOTO":
            w.write_goto(p.arg1())
        elif tipo == "C_IF":
            w.write_if(p.arg1())
        elif tipo == "C_FUNCTION":
            w.write_function(p.arg1(), p.arg2())
        elif tipo == "C_RETURN":
            w.write_return()
        elif tipo == "C_CALL":
            w.write_call(p.arg1(), p.arg2())
    
    w.close()


if __name__ == "__main__":
    main()