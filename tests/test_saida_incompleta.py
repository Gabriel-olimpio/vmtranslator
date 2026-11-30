
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from main import main


class SaidaIncompletaTest(unittest.TestCase):

    def test_preserva_asm_quando_ocorre_erro(self):
        with TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "Teste.vm"
            saida = Path(pasta) / "Teste.asm"
            temporario = Path(pasta) / "Teste.asm.tmp"

            arquivo.write_text(
                "push constant 10\npush banana 5\n"
            )
            saida.write_text("conteudo anterior")

            with patch("sys.argv", ["main.py", str(arquivo)]):
                with self.assertRaises(ValueError):
                    main()

            self.assertEqual(
                saida.read_text(), "conteudo anterior"
            )
            self.assertFalse(temporario.exists())
