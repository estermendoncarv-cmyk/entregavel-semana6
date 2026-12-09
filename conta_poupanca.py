from conta import Conta


class ContaPoupanca(Conta):
    """Conta poupança: calcula rendimento percentual sobre o saldo."""

    def __init__(self, numero: str, titular: str, saldo: float = 0.0,
                 taxa_rendimento: float = 0.005):
        super().__init__(numero, titular, saldo)
        self.taxa_rendimento = taxa_rendimento

    @property
    def taxa_rendimento(self):
        return self.__taxa_rendimento

    @taxa_rendimento.setter
    def taxa_rendimento(self, valor):
        valor = float(valor)
        if valor < 0 or valor > 1:
            raise ValueError("A taxa deve estar entre 0 e 1 (0% a 100%).")
        self.__taxa_rendimento = valor

    def calcular_rendimento(self) -> float:
        return self.saldo * self.taxa_rendimento

    def __str__(self):
        return (f"Conta Poupança {self.numero} | Titular: {self.titular} | "
                f"Saldo: R$ {self.saldo:.2f} | Rendimento previsto: "
                f"R$ {self.calcular_rendimento():.2f}")

    def __repr__(self):
        return (f"ContaPoupanca(numero={self.numero!r}, titular={self.titular!r}, "
                f"saldo={self.saldo!r}, taxa_rendimento={self.taxa_rendimento!r})")
