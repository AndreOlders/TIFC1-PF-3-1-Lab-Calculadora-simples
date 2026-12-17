import io
import runpy
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


MAIN_FILE = "main.py"


def executar_calculadora(entradas):
	saida = io.StringIO()

	with patch("builtins.input", side_effect=entradas), redirect_stdout(saida):
		runpy.run_path(MAIN_FILE, run_name="__main__")

	return saida.getvalue()


class CarregadorEmOrdem(unittest.TestLoader):
	def getTestCaseNames(self, testCaseClass):
		return [
			nome
			for nome in testCaseClass.__dict__
			if nome.startswith(self.testMethodPrefix)
			and callable(getattr(testCaseClass, nome))
		]


class TestCalculadora(unittest.TestCase):
	def test_01_menu_de_operacoes(self):
		saida = executar_calculadora(["1", "0", "0", "n"])
		saida_normalizada = saida.casefold()

		self.assertIn("=== calculadora ===".casefold(), saida_normalizada)
		self.assertIn("1 - adição".casefold(), saida_normalizada)
		self.assertIn("2 - subtração".casefold(), saida_normalizada)
		self.assertIn("3 - multiplicação".casefold(), saida_normalizada)
		self.assertIn("4 - divisão".casefold(), saida_normalizada)

	def test_02_adicao(self):
		saida = executar_calculadora(["1", "2", "3", "n"])
		self.assertIn("Resultado: 5.0", saida)

	def test_03_subtracao(self):
		saida = executar_calculadora(["2", "8", "3", "n"])
		self.assertIn("Resultado: 5.0", saida)

	def test_04_multiplicacao(self):
		saida = executar_calculadora(["3", "4", "2.5", "n"])
		self.assertIn("Resultado: 10.0", saida)

	def test_05_divisao(self):
		saida = executar_calculadora(["4", "10", "2", "n"])
		self.assertIn("Resultado: 5.0", saida)

	def test_06_divisao_por_zero(self):
		saida = executar_calculadora(["4", "10", "0", "n"])
		self.assertIn("Não é possível dividir por zero.", saida)

	def test_07_operacao_invalida(self):
		saida = executar_calculadora(["9", "10", "2", "n"])
		self.assertIn("Operação inválida.", saida)


if __name__ == "__main__":
	unittest.main(testLoader=CarregadorEmOrdem(), verbosity=2)
