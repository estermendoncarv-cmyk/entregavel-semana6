"""Demonstração exigida: mais de 10 objetos, polimorfismo e exceções."""

from cliente import Cliente
from conta_corrente import ContaCorrente
from conta_poupanca import ContaPoupanca
from banco import Banco


def demonstrar():
    banco = Banco("Banco CEUMA - Demonstração")
    clientes = [
        Cliente("Ana Souza", "11111111111", "ana@email.com"),
        Cliente("Bruno Lima", "22222222222", "bruno@email.com"),
        Cliente("Carla Santos", "33333333333", "carla@email.com"),
        Cliente("Diego Costa", "44444444444", "diego@email.com"),
        Cliente("Elisa Rocha", "55555555555", "elisa@email.com"),
    ]

    for cliente in clientes:
        banco.cadastrar_cliente(cliente)

    contas = [
        ContaCorrente("CC001", clientes[0].nome, 1000),
        ContaPoupanca("CP001", clientes[0].nome, 1500),
        ContaCorrente("CC002", clientes[1].nome, 800),
        ContaPoupanca("CP002", clientes[1].nome, 2000),
        ContaCorrente("CC003", clientes[2].nome, 500),
        ContaPoupanca("CP003", clientes[2].nome, 3000),
        ContaCorrente("CC004", clientes[3].nome, 1200),
        ContaPoupanca("CP004", clientes[3].nome, 2500),
        ContaCorrente("CC005", clientes[4].nome, 700),
        ContaPoupanca("CP005", clientes[4].nome, 3500),
    ]

    for i, conta in enumerate(contas):
        banco.abrir_conta(clientes[i // 2], conta)

    print("\\n--- SISTEMA E OBJETOS CRIADOS ---")
    print(banco)
    for cliente in clientes:
        print(cliente)
    for conta in contas:
        print(conta)

    print("\\n--- DEMONSTRAÇÃO DE POLIMORFISMO ---")
    # A mesma chamada produz resultados diferentes conforme o tipo da conta.
    for conta in contas:
        print(f"{conta.numero}: rendimento = R$ {conta.calcular_rendimento():.2f}")

    print("\\n--- MÉTODOS ESPECIAIS ---")
    print("Representação:", repr(contas[0]))
    print("Contas ordenadas por saldo:")
    for conta in sorted(contas):
        print(f"{conta.numero}: R$ {conta.saldo:.2f}")
    print("Comparação de contas:", contas[0] == contas[1])

    print("\\n--- TRATAMENTO DE EXCEÇÕES ---")
    try:
        contas[0].sacar(999999)
    except ValueError as erro:
        print("Exceção tratada:", erro)

    try:
        contas[0].depositar(-50)
    except ValueError as erro:
        print("Exceção tratada:", erro)

    try:
        Cliente("X", "123", "email-invalido")
    except ValueError as erro:
        print("Exceção tratada:", erro)


if __name__ == "__main__":
    demonstrar()
