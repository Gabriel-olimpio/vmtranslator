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
        nome = comando[0]

        tipos = {
            "push": ("C_PUSH", 3),
            "pop": ("C_POP", 3),
            "label": ("C_LABEL", 2),
            "goto": ("C_GOTO", 2),
            "if-goto": ("C_IF", 2),
            "function": ("C_FUNCTION", 3),
            "call": ("C_CALL", 3),
            "return": ("C_RETURN", 1),
        }

        if nome in ARITHMETICS:
            tipo, esperado = "C_ARITHMETIC", 1
        elif nome in tipos:
            tipo, esperado = tipos[nome]
        else:
            raise ValueError(f"Comando não suportado: {nome}")

        if len(comando) != esperado:
            raise ValueError(
                f"Quantidade de argumentos inválida: {' '.join(comando)}"
            )

        return tipo


    def arg1(self):
        comando = self.comandos[self.indice]
        tipo = self.command_type()

        if tipo == "C_ARITHMETIC":
            return comando[0]

        if tipo in ("C_PUSH", "C_POP"):
            segmento = comando[1]
            validos = ("constant", "local", "argument", "this",
                       "that", "temp", "pointer", "static")

            if segmento not in validos:
                raise ValueError(f"Segmento inválido: {segmento}")

            if tipo == "C_POP" and segmento == "constant":
                raise ValueError("Não é permitido pop constant")

        if tipo != "C_RETURN":
            return comando[1]

    def arg2(self):
        comando = self.comandos[self.indice]

        if comando[0] not in ("push", "pop", "function", "call"):
            return None

        try:
            numero = int(comando[2])
        except ValueError:
            raise ValueError(f"Número inválido: {comando[2]}") from None

        if numero < 0 or numero > 32767:
            raise ValueError(f"Número fora do intervalo: {numero}")
        
        if comando[0] in ("push", "pop"):
            segmento = comando[1]

            if segmento == "pointer" and numero > 1:
                raise ValueError("Pointer aceita apenas índices 0 e 1")

            if segmento == "temp" and numero > 7:
                raise ValueError("Temp aceita apenas índices de 0 a 7")


        return numero
