from conta import Conta


class ContaCorrente(Conta):
    """Conta corrente: não possui rendimento automático."""

    def __init__(self, numero: str, titular: str, saldo: float = 0.0,
                 tarifa_mensal: float = 12.0):
        super().__init__(numero, titular, saldo)
        self.tarifa_mensal = tarifa_mensal

    @property
    def tarifa_mensal(self):
        return self.__tarifa_mensal

    @tarifa_mensal.setter
    def tarifa_mensal(self, valor):
        valor = float(valor)
        if valor < 0:
            raise ValueError("A tarifa mensal não pode ser negativa.")
        self.__tarifa_mensal = valor

    def calcular_rendimento(self) -> float:
        return 0.0

    def __str__(self):
        return (f"Conta Corrente {self.numero} | Titular: {self.titular} | "
                f"Saldo: R$ {self.saldo:.2f} | Tarifa: R$ {self.tarifa_mensal:.2f}")

    def __repr__(self):
        return (f"ContaCorrente(numero={self.numero!r}, titular={self.titular!r}, "
                f"saldo={self.saldo!r}, tarifa_mensal={self.tarifa_mensal!r})")
