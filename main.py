from parser import Parser


p = Parser("/Users/gabriel.andre/Eng. Comp./2º Período/Compiladores/nand2tetris/projects/7/StackArithmetic/SimpleAdd/SimpleAdd.vm")

while p.has_more_commands():
    p.advance()
    print(p.command_type(), p.arg1())