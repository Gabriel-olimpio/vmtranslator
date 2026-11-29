
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


class MainTest(unittest.TestCase):

    def setUp(self):
        self.pasta = TemporaryDirectory()
        self.addCleanup(self.pasta.cleanup)

    def traduzir(self, codigo, nome="Teste"):
        entrada = Path(self.pasta.name) / f"{nome}.vm"
        entrada.write_text(codigo)

        main = Path(__file__).resolve().parent.parent / "main.py"

        subprocess.run(
            [sys.executable, str(main), str(entrada)],
            check=True
        )

        saida = entrada.with_suffix(".asm")
        self.assertTrue(saida.exists())

        return saida.read_text()

    def test_gera_assembly_para_soma(self):
        asm = self.traduzir(
            "push constant 7\n"
            "push constant 5\n"
            "add\n"
        )

        self.assertIn("@7", asm)
        self.assertIn("@5", asm)
        self.assertIn("M=D+M", asm)

    def test_ignora_comentarios(self):
        asm = self.traduzir(
            "// comentario\n"
            "\n"
            "push constant 3 // valor\n"
        )

        self.assertIn("@3", asm)
        self.assertNotIn("@comentario", asm)

    def test_gera_pop_local(self):
        asm = self.traduzir(
            "push constant 8\n"
            "pop local 2\n"
        )

        self.assertIn("@LCL", asm)
        self.assertIn("@R13", asm)

    def test_gera_simbolo_static(self):
        asm = self.traduzir(
            "push constant 9\n"
            "pop static 3\n",
            "Exemplo"
        )

        self.assertIn("@Exemplo.3", asm)


if __name__ == "__main__":
    unittest.main()
