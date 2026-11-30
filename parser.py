ARITHMETICS = {"add", "sub", "and", "or", "neg", "not", "eq", "lt", "gt"}

class Parser:
    def __init__(self, file_name):
        
        with open(file_name) as f:
            self.comandos = []
            for linha in f:
                linha = linha.split("//")[0].strip()
                if linha:
                    self.comandos.append(linha.split())
        
        self.indice = -1

    def has_more_commands(self):
        return (self.indice + 1) < len(self.comandos)  

    def advance(self):
        self.indice += 1    


    def command_type(self):
        comando = self.comandos[self.indice]

        if comando[0] == "push":
            return "C_PUSH"
        elif comando[0] == "pop":
            return "C_POP"
        elif comando[0] == "label":
            return "C_LABEL"
        elif comando[0] == "goto":
            return "C_GOTO"
        elif comando[0] == "if-goto":
            return "C_IF"
        elif comando[0] in ARITHMETICS:
            return "C_ARITHMETIC"
        elif comando[0] == "function":
            return "C_FUNCTION"
        elif comando[0] == "return":
            return "C_RETURN"
        elif comando[0] == "call":
            return "C_CALL"
        else:
            raise ValueError(f"Comando não suportado: {comando[0]}")

    def arg1(self):
        comando = self.comandos[self.indice]
        tipo = self.command_type()
        if tipo == "C_ARITHMETIC":
            return comando[0]
        elif tipo in ("C_PUSH", "C_POP", "C_LABEL", "C_GOTO", "C_IF", "C_FUNCTION", "C_CALL"):
            return comando[1]



    def arg2(self):
        comando = self.comandos[self.indice]
        if comando[0] in ("push", "pop", "function", "call"):
            return int(comando[2])