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

SEGMENTOS = {
    "local": "LCL",
    "argument": "ARG",
    "this": "THIS",
    "that": "THAT",
}

POINTER = {0: "THIS", 1: "THAT"}

class CodeWriter:
    def __init__(self, asm_path):
        self.arquivo = open(asm_path, "w")
        self.contador = 0
        self.nome_arquivo = None 
        self.funcao_atual = None
        self.contador_ret = 0

    def _escrever(self, linhas):
         for linha in linhas:
              self.arquivo.write(linha + "\n")

    def set_file_name(self, nome):
        self.nome_arquivo = nome
        self.funcao_atual = None



    def _simbolo_static(self, indice):
        if self.nome_arquivo is None:
            raise ValueError("set_file_name() deve ser chamado antes de static")
        return f"{self.nome_arquivo}.{indice}"

    def _simbolo_rotulo(self, rotulo):
        if self.funcao_atual is not None:
            return f"{self.funcao_atual}${rotulo}"
        if self.nome_arquivo is None:
            raise ValueError("set_file_name() deve ser chamado antes de usar rótulos")
        return f"{self.nome_arquivo}${rotulo}"

    def _novo_rotulo_retorno(self):
        base = self.funcao_atual or self.nome_arquivo or "BOOTSRAP"
        rotulo = f"{base}$ret.{self.contador_ret}"
        self.contador_ret += 1
        return rotulo

    
    def write_push(self, segmento, indice):
        self._escrever([f"// push {segmento} {indice}"])
        
        if segmento == "constant":
            self._escrever([f"@{indice}", "D=A"])
        elif segmento in SEGMENTOS:  
            self._escrever([
                f"@{indice}",
                "D=A",
                f"@{SEGMENTOS[segmento]}",
                "A=D+M",
                "D=M",
            ])
        elif segmento == "temp":
            self._validar_temp(indice)
            self._escrever([f"@{5 + indice}", "D=M"])

        elif segmento == "pointer":
            simbolo = self._simbolo_pointer(indice)
            self._escrever([f"@{simbolo}", "D=M"])

        elif segmento == "static":
            simbolo = self._simbolo_static(indice)
            self._escrever([f"@{simbolo}", "D=M"])
        else: 
            raise ValueError(f"Segmento não suportado: {segmento}")
        
        self._empilhar_d()

    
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

    def write_label(self, rotulo):
        simbolo = self._simbolo_rotulo(rotulo)
        self._escrever([f"// label {rotulo}", f"({simbolo})"])
    
    def write_goto(self, rotulo):
        simbolo = self._simbolo_rotulo(rotulo)
        self._escrever([
            f"// goto {rotulo}",
            f"@{simbolo}",
            "0;JMP",
        ])
    
    def write_if(self, rotulo):
        simbolo = self._simbolo_rotulo(rotulo)
        self._escrever([
            f"// if-goto {rotulo}",
            "@SP",
            "AM=M-1",
            "D=M",
            f"@{simbolo}",
            "D;JNE",
        ])

    def write_pop(self, segmento, indice):
        self._escrever([f"// pop {segmento} {indice}"])

        if segmento in SEGMENTOS:
            self._escrever([
                f"@{indice}",
                "D=A",
                f"@{SEGMENTOS[segmento]}",
                "D=D+M",
                "@R13",
                "M=D",
                "@SP",
                "AM=M-1",
                "D=M",
                "@R13",
                "A=M",
                "M=D",
            ])

        elif segmento == "temp":
            self._validar_temp(indice)
            self._escrever([
                "@SP",
                "AM=M-1",
                "D=M",
                f"@{5 + indice}",
                "M=D",
            ])
        elif segmento == "pointer":
            simbolo = self._simbolo_pointer(indice)
            self._escrever([
                "@SP",
                "AM=M-1",
                "D=M",
                f"@{simbolo}",
                "M=D",
                ])
        elif segmento == "static":
            simbolo = self._simbolo_static(indice)
            self._escrever([
                "@SP",
                "AM=M-1",
                "D=M",
                f"@{simbolo}",
                "M=D",
            ])
        else:
            raise ValueError(f"Segmento não suportado: {segmento}")

    def write_function(self, nome, n_locais):
        self.funcao_atual = nome
        self._escrever([f"// function {nome} {n_locais}", f"({nome})"])

        if n_locais > 0:
            self._escrever(["D=0"])
            for _ in range(n_locais):
                self._empilhar_d()

    def write_return(self):
        self._escrever(["// return"])
        # frame = LCL ; ret = RAM[frame - 5]
        self._escrever([
            "@LCL",
            "D=M",
            "@R13",
            "M=D",          # R13 = frame
            "@5",
            "A=D-A",        # A = frame - 5
            "D=M",
            "@R14",
            "M=D",          # R14 = endereço de retorno
        ])
        # RAM[ARG] = pop() ; SP = ARG + 1
        self._escrever([
            "@SP",
            "AM=M-1",
            "D=M",
            "@ARG",
            "A=M",
            "M=D",
            "@ARG",
            "D=M+1",
            "@SP",
            "M=D",
        ])
        # restaura THAT, THIS, ARG, LCL a partir de frame - 1 ... frame - 4
        for simbolo in ("THAT", "THIS", "ARG", "LCL"):
            self._escrever([
                "@R13",
                "AM=M-1",   # R13 = R13 - 1 ; A = esse endereço
                "D=M",
                f"@{simbolo}",
                "M=D",
            ])
        # goto ret
        self._escrever([
            "@R14",
            "A=M",
            "0;JMP",
        ])

    def write_call(self, nome, n_args):
        rotulo_ret = self._novo_rotulo_retorno()
        self._escrever([f"// call {nome} {n_args}"])

        # push endereco de retorno
        self._escrever([f"@{rotulo_ret}", "D=A"])
        self._empilhar_d()

        #push LCL, ARG, THAT, THIS
        for simbolo in ("LCL", "ARG", "THIS", "THAT"):
            self._escrever([f"@{simbolo}", "D=M"])
            self._empilhar_d()

        # LCL = SP
        self._escrever([
            "@SP",
            "D=M",
            "@LCL",
            "M=D",
        ])

        # ARG = SP - 5 - n_args
        self._escrever([
            "@SP",
            "D=M",
            f"@{5 + n_args}",
            "D=D-A",
            "@ARG",
            "M=D",
        ])

        

        # goto nome ; (rotulo_ret)
        self._escrever([
            f"@{nome}",
            "0;JMP",
            f"({rotulo_ret})",
        ])

    def write_init(self):
        self._escrever([
            "// bootstrap",
            "@256",
            "D=A",
            "@SP",
            "M=D",
        ])
        self.write_call("Sys.init", 0)


    def _validar_temp(self, indice):
        if not 0 <= indice <= 7:
            raise ValueError(f"Indice de temp fora do intervalo 0-7: {indice}")
    

    def close(self):
        self.arquivo.close()

    def _empilhar_d(self):
        self._escrever([
            "@SP",
            "A=M",
            "M=D",
            "@SP",
            "M=M+1",
        ])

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

    def _simbolo_pointer(self, indice):
        if indice not in POINTER:
            raise ValueError(f"Indice de pointer deve ser 0 ou 1: {indice}")
        return POINTER[indice]
