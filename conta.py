from abc import ABC, abstractmethod


class Conta(ABC):
    """Classe abstrata que representa os dados e operações comuns de uma conta."""

    def __init__(self, numero: str, titular: str, saldo: float = 0.0):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    @property
    def numero(self):
        return self.__numero

    @numero.setter
    def numero(self, valor):
        valor = str(valor).strip()
        if not valor:
            raise ValueError("O número da conta não pode ficar vazio.")
        self.__numero = valor

    @property
    def titular(self):
        return self.__titular

    @titular.setter
    def titular(self, valor):
        valor = str(valor).strip()
        if len(valor) < 2:
            raise ValueError("O nome do titular deve ter pelo menos 2 caracteres.")
        self.__titular = valor

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, valor):
        valor = float(valor)
        if valor < 0:
            raise ValueError("O saldo inicial não pode ser negativo.")
        self.__saldo = valor

    def depositar(self, valor: float):
        valor = float(valor)
        if valor <= 0:
            raise ValueError("O depósito deve ser maior que zero.")
        self.__saldo += valor

    def sacar(self, valor: float):
        valor = float(valor)
        if valor <= 0:
            raise ValueError("O saque deve ser maior que zero.")
        if valor > self.__saldo:
            raise ValueError("Saldo insuficiente.")
        self.__saldo -= valor

    @abstractmethod
    def calcular_rendimento(self) -> float:
        """Calcula o rendimento da conta conforme seu tipo."""
        raise NotImplementedError

    def __str__(self):
        return (f"Conta {self.numero} | Titular: {self.titular} | "
                f"Saldo: R$ {self.saldo:.2f}")

    def __repr__(self):
        return (f"{self.__class__.__name__}(numero={self.numero!r}, "
                f"titular={self.titular!r}, saldo={self.saldo!r})")

    def __eq__(self, outra):
        if not isinstance(outra, Conta):
            return NotImplemented
        return self.numero == outra.numero

    def __lt__(self, outra):
        if not isinstance(outra, Conta):
            return NotImplemented
        return self.saldo < outra.saldo
