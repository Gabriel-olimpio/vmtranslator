
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from codewriter import CodeWriter


class CodeWriterTest(unittest.TestCase):

    def setUp(self):
        self.pasta = TemporaryDirectory()
        self.addCleanup(self.pasta.cleanup)

        self.saida = Path(self.pasta.name) / "teste.asm"
        self.writer = CodeWriter(self.saida)
        self.writer.set_file_name("Exemplo")
        self.addCleanup(self.writer.close)

    def ler_assembly(self):
        self.writer.close()
        return self.saida.read_text()

    def test_push_constant(self):
        self.writer.write_push("constant", 5)
        asm = self.ler_assembly()

        self.assertIn("@5\nD=A", asm)
        self.assertIn("@SP\nA=M\nM=D", asm)

    def test_pop_local(self):
        self.writer.write_pop("local", 2)
        asm = self.ler_assembly()

        self.assertIn("@LCL", asm)
        self.assertIn("@R13", asm)
        self.assertIn("AM=M-1", asm)

    def test_add(self):
        self.writer.write_arithmetic("add")

        self.assertIn("M=D+M", self.ler_assembly())

    def test_comparacoes_tem_rotulos_diferentes(self):
        self.writer.write_arithmetic("eq")
        self.writer.write_arithmetic("eq")
        asm = self.ler_assembly()

        self.assertIn("(EQ_TRUE_0)", asm)
        self.assertIn("(EQ_TRUE_1)", asm)

    def test_static_usa_nome_do_arquivo(self):
        self.writer.write_push("static", 3)
        self.writer.write_pop("static", 3)
        asm = self.ler_assembly()

        self.assertEqual(asm.count("@Exemplo.3"), 2)


if __name__ == "__main__":
    unittest.main()
