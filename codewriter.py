OPERACOES_BINARIAS = {
    "add": "M=D+M",
    "sub": "M=M-D",
    "and": "M=D&M",
    "or":  "M=D|M",
}

OPERACOES_UNARIAS = {
        "neg": "M=-M",
        "not": "M=!M",
}

COMPARACOES = {
    # comando: (destino se x<0, destino se x>=0, salto final)
    "lt": ("TRUE",  "FALSE", "JLT"),
    "gt": ("FALSE", "TRUE",  "JGT"),
}

class CodeWriter:
    def __init__(self, asm_path):
        self.arquivo = open(asm_path, "w")
        self.contador = 0

    def _escrever(self, linhas):
         for linha in linhas:
              self.arquivo.write(linha + "\n")


    def write_push(self, segmento, indice):
        if segmento != "constant":
            raise ValueError(f"Segmento não suportado {segmento}")
        self._escrever([
            f"@{indice}",
            "D=A",
            "@SP",
            "A=M",
            "M=D",
            "@SP",
            "M=M+1"
        ])
    
    def write_arithmetic(self, comando):
        self._escrever([f"// {comando}"])
        
        if comando in OPERACOES_BINARIAS:
            self._escrever([
                "@SP",
                "M=M-1",
                "A=M",
                "D=M",
                "A=A-1",
                OPERACOES_BINARIAS[comando],
            ])
        elif comando in OPERACOES_UNARIAS:
            self._escrever([
                "@SP",
                "A=M-1",
                OPERACOES_UNARIAS[comando],
            ])
        elif comando in ("eq", "lt", "gt"):
            self._comparacao(comando)
        else:
            raise ValueError(f"Comando não suportado: {comando}")


    def close(self):
        self.arquivo.close()


    def _comparacao(self, comando):
        n = self.contador
        self.contador += 1

        pre = comando.upper()
        verdadeiro = f"{pre}_TRUE_{n}"
        falso = f"{pre}_FALSE_{n}"
        fim = f"{pre}_END_{n}"

        if comando == "eq":
            self._escrever([
                "@SP",
                "M=M-1",
                "A=M",
                "D=M",
                "A=A-1",
                "D=M-D",
                f"@{verdadeiro}",
                "D;JEQ",
            ])
        else:
            x_neg, x_pos, salto = COMPARACOES[comando]
            destino_x_neg = f"{pre}_{x_neg}_{n}"
            destino_x_pos = f"{pre}_{x_pos}_{n}"
            y_neg = f"{pre}_YNEG_{n}"
            mesmo_sinal = f"{pre}_SAME_{n}"

            self._escrever([
                "@SP",
                "M=M-1",
                "A=M",
                "D=M",              # D = y
                f"@{y_neg}",
                "D;JLT",            # y < 0 ?

                # y >= 0
                "@SP",
                "A=M-1",
                "D=M",              # D = x
                f"@{destino_x_neg}",
                "D;JLT",            # x < 0: sinais diferentes
                f"@{mesmo_sinal}",
                "0;JMP",            # x >= 0: mesmo sinal

                f"({y_neg})",       # y < 0
                "@SP",
                "A=M-1",
                "D=M",              # D = x
                f"@{destino_x_pos}",
                "D;JGE",            # x >= 0: sinais diferentes
                                    # senão, cai em mesmo_sinal

                f"({mesmo_sinal})",
                "@SP",
                "A=M",
                "D=M",              # D = y
                "A=A-1",
                "D=M-D",            # D = x - y (seguro, sem estouro)
                f"@{verdadeiro}",
                f"D;{salto}",
            ])

        # ramo falso (o eq também cai aqui)
        self._escrever([
            f"({falso})",
            "@SP",
            "A=M-1",
            "M=0",
            f"@{fim}",
            "0;JMP",
            f"({verdadeiro})",
            "@SP",
            "A=M-1",
            "M=-1",
            f"({fim})",
        ])
