import re


class Cliente:
    """Representa um cliente. Mantém suas contas por composição."""

    def __init__(self, nome: str, cpf: str, email: str):
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.contas = []

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        valor = str(valor).strip()
        if len(valor) < 2:
            raise ValueError("O nome deve ter pelo menos 2 caracteres.")
        self.__nome = valor

    @property
    def cpf(self):
        return self.__cpf

    @cpf.setter
    def cpf(self, valor):
        digitos = re.sub(r"\D", "", str(valor))
        if len(digitos) != 11:
            raise ValueError("O CPF deve conter 11 dígitos.")
        self.__cpf = digitos

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, valor):
        valor = str(valor).strip()
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", valor):
            raise ValueError("Informe um e-mail válido.")
        self.__email = valor

    def adicionar_conta(self, conta):
        from conta import Conta
        if not isinstance(conta, Conta):
            raise TypeError("O objeto informado não é uma conta válida.")
        if conta not in self.contas:
            self.contas.append(conta)

    def __str__(self):
        return f"Cliente: {self.nome} | CPF: {self.cpf} | E-mail: {self.email}"

    def __repr__(self):
        return f"Cliente(nome={self.nome!r}, cpf={self.cpf!r}, email={self.email!r})"
