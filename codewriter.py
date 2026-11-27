class CodeWriter:
    def __init__(self, asm_path):
        self.arquivo = open(asm_path, "w")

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
        if comando != "add":
            raise ValueError(f"Comando não suportado {comando}")
        self._escrever([
            "@SP",
            "M=M-1",
            "A=M",
            "D=M",
            "A=A-1",
            "M=D+M",
        ])


    def close(self):
        self.arquivo.close()