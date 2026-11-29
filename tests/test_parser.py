
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from parser import Parser


class ParserTest(unittest.TestCase):

    def setUp(self):
        self.pasta = TemporaryDirectory()
        self.addCleanup(self.pasta.cleanup)
        self.arquivo = Path(self.pasta.name) / "exemplo.vm"

    def test_ignora_comentarios_e_linhas_vazias(self):
        self.arquivo.write_text("// comentario\n\npush constant 7 // teste\n")
        parser = Parser(self.arquivo)

        parser.advance()

        self.assertEqual(parser.command_type(), "C_PUSH")
        self.assertEqual(parser.arg1(), "constant")
        self.assertEqual(parser.arg2(), 7)
        self.assertFalse(parser.has_more_commands())

    def test_reconhece_pop(self):
        self.arquivo.write_text("pop local 2\n")
        parser = Parser(self.arquivo)

        parser.advance()

        self.assertEqual(parser.command_type(), "C_POP")
        self.assertEqual(parser.arg1(), "local")
        self.assertEqual(parser.arg2(), 2)

    def test_reconhece_operacao_aritmetica(self):
        self.arquivo.write_text("add\n")
        parser = Parser(self.arquivo)

        parser.advance()

        self.assertEqual(parser.command_type(), "C_ARITHMETIC")
        self.assertEqual(parser.arg1(), "add")

    def test_rejeita_comando_desconhecido(self):
        self.arquivo.write_text("comando_invalido\n")
        parser = Parser(self.arquivo)

        parser.advance()

        with self.assertRaises(ValueError):
            parser.command_type()


if __name__ == "__main__":
    unittest.main()
