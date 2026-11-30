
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

    def test_rejeita_quantidade_incorreta_de_argumentos(self):
        comandos = [
            "push constant",
            "call Main.main",
            "goto",
            "return 1",
            "add 2",
        ]

        for comando in comandos:
            with self.subTest(comando=comando):
                self.arquivo.write_text(comando)
                parser = Parser(self.arquivo)
                parser.advance()

                with self.assertRaises(ValueError):
                    parser.command_type()

    def test_rejeita_numeros_invalidos(self):
        comandos = [
            "push constant abc",
            "pop local -1",
            "function Main.main -2",
            "call Main.main x",
            "push constant 32768",
        ]

        for comando in comandos:
            with self.subTest(comando=comando):
                self.arquivo.write_text(comando)
                parser = Parser(self.arquivo)
                parser.advance()

                with self.assertRaises(ValueError):
                    parser.command_type()
                    parser.arg2()
                    
    def test_rejeita_segmentos_invalidos(self):
        comandos = [
            "push banana 2",
            "pop invalido 0",
            "pop constant 5",
        ]

        for comando in comandos:
            with self.subTest(comando=comando):
                self.arquivo.write_text(comando)
                parser = Parser(self.arquivo)
                parser.advance()

                with self.assertRaises(ValueError):
                    parser.arg1()


    def test_rejeita_indices_invalidos(self):
        comandos = [
            "push pointer 2",
            "pop pointer 3",
            "push temp 8",
            "pop temp 9",
        ]

        for comando in comandos:
            with self.subTest(comando=comando):
                self.arquivo.write_text(comando)
                parser = Parser(self.arquivo)
                parser.advance()

                with self.assertRaises(ValueError):
                    parser.arg2()


    def test_comandos_parte2(self):
        casos = [
            ("label LOOP", "C_LABEL", "LOOP", None),
            ("goto LOOP", "C_GOTO", "LOOP", None),
            ("if-goto LOOP", "C_IF", "LOOP", None),
            ("function Main.f 2", "C_FUNCTION", "Main.f", 2),
            ("call Main.f 1", "C_CALL", "Main.f", 1),
            ("return", "C_RETURN", None, None),
        ]

        for comando, tipo, arg1, arg2 in casos:
            with self.subTest(comando=comando):
                self.arquivo.write_text(comando)
                parser = Parser(self.arquivo)
                parser.advance()

                self.assertEqual(parser.command_type(), tipo)
                self.assertEqual(parser.arg1(), arg1)
                self.assertEqual(parser.arg2(), arg2)


if __name__ == "__main__":
    unittest.main()
