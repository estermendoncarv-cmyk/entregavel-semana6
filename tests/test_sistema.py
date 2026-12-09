
import unittest

from cliente import Cliente
from conta_corrente import ContaCorrente
from conta_poupanca import ContaPoupanca
from banco import Banco


class TestSistemaBancario(unittest.TestCase):
    def setUp(self):
        self.cliente = Cliente(
            "Maria Silva",
            "12345678901",
            "maria@email.com"
        )
        self.corrente = ContaCorrente(
            "001", "Maria Silva", 100
        )
        self.poupanca = ContaPoupanca(
            "002", "Maria Silva", 1000
        )

    def test_deposito(self):
        self.corrente.depositar(50)
        self.assertEqual(self.corrente.saldo, 150)

    def test_saque(self):
        self.corrente.sacar(30)
        self.assertEqual(self.corrente.saldo, 70)

    def test_nao_permite_saldo_negativo(self):
        with self.assertRaises(ValueError):
            self.corrente.sacar(200)

    def test_nao_permite_deposito_negativo(self):
        with self.assertRaises(ValueError):
            self.corrente.depositar(-1)

    def test_rendimento_poupanca(self):
        self.assertAlmostEqual(
            self.poupanca.calcular_rendimento(), 5
        )

    def test_rendimento_conta_corrente(self):
        self.assertEqual(
            self.corrente.calcular_rendimento(), 0
        )

    def test_validacao_email(self):
        with self.assertRaises(ValueError):
            Cliente("João Silva", "12345678901", "email-invalido")

    def test_banco_abre_conta(self):
        banco = Banco("Banco CEUMA")
        banco.cadastrar_cliente(self.cliente)
        banco.abrir_conta(self.cliente, self.corrente)
        self.assertEqual(len(banco.contas), 1)

    def test_numero_de_conta_duplicado(self):
        banco = Banco("Banco CEUMA")
        banco.cadastrar_cliente(self.cliente)
        banco.abrir_conta(self.cliente, self.corrente)

        with self.assertRaises(ValueError):
            banco.abrir_conta(
                self.cliente,
                ContaPoupanca("001", "Maria Silva", 50)
            )

    def test_igualdade_por_numero(self):
        outra = ContaCorrente("001", "Outra Pessoa", 10)
        self.assertEqual(self.corrente, outra)


if __name__ == "__main__":
    unittest.main()
