import sys
from pathlib import Path

from codewriter import CodeWriter
from parser import Parser


def traduzir_arquivo(entrada, w):
    w.set_file_name(entrada.stem)
    p = Parser(entrada)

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



def main():

    if len(sys.argv) != 2:
        print("uso: python main.py <arquivo.vm>")
        sys.exit(1)
    
    caminho = Path(sys.argv[1])

    if caminho.is_dir():
        arquivos = sorted(
            arquivo
            for arquivo in caminho.glob("*.vm")
            if arquivo.is_file()
        )
        
        if not arquivos:
            print("erro: nenhum arquivo .vm na pasta")
            sys.exit(1)
        saida = caminho / f"{caminho.resolve().name}.asm"
        com_bootstrap = any(a.name == "Sys.vm" for a in arquivos)
    elif caminho.suffix == ".vm" and caminho.is_file():
        arquivos = [caminho]
        saida = caminho.with_suffix(".asm")
        com_bootstrap = False
    else: 
        print("erro: a entrada tem que ser um arquivo .vm ou uma pasta")
        sys.exit(1)


    temporario = saida.with_suffix(".asm.tmp")
    w = CodeWriter(temporario)

    try:
        if com_bootstrap:
            w.write_init()

        for arquivo in arquivos:
            traduzir_arquivo(arquivo, w)

        w.close()
        temporario.replace(saida)

    except Exception:
        w.close()
        temporario.unlink(missing_ok=True)
        raise

if __name__ == "__main__":
    main()