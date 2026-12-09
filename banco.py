from cliente import Cliente
from conta import Conta


class Banco:
    """Gerencia clientes e contas do sistema."""

    def __init__(self, nome: str):
        self.nome = nome
        self.clientes = []
        self.contas = []

    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        valor = str(valor).strip()
        if len(valor) < 2:
            raise ValueError("O nome do banco deve ter pelo menos 2 caracteres.")
        self.__nome = valor

    def cadastrar_cliente(self, cliente: Cliente):
        if not isinstance(cliente, Cliente):
            raise TypeError("É necessário informar um objeto Cliente.")
        if any(c.cpf == cliente.cpf for c in self.clientes):
            raise ValueError("Já existe um cliente cadastrado com esse CPF.")
        self.clientes.append(cliente)

    def abrir_conta(self, cliente: Cliente, conta: Conta):
        if cliente not in self.clientes:
            raise ValueError("Cadastre o cliente antes de abrir uma conta.")
        if any(c.numero == conta.numero for c in self.contas):
            raise ValueError("Já existe uma conta com esse número.")
        self.contas.append(conta)
        cliente.adicionar_conta(conta)

    def buscar_conta(self, numero: str):
        for conta in self.contas:
            if conta.numero == str(numero):
                return conta
        raise ValueError("Conta não encontrada.")

    def __str__(self):
        return (f"{self.nome} | Clientes: {len(self.clientes)} | "
                f"Contas: {len(self.contas)}")

    def __repr__(self):
        return f"Banco(nome={self.nome!r}, clientes={len(self.clientes)}, contas={len(self.contas)})"
