from banco import Banco
from cliente import Cliente
from conta_corrente import ContaCorrente
from conta_poupanca import ContaPoupanca


def ler_valor(mensagem):
    """Lê um número monetário e trata entradas inválidas."""
    try:
        return float(input(mensagem).replace(",", "."))
    except ValueError:
        raise ValueError("Digite um valor numérico válido.")


def executar():
    banco = Banco("Banco CEUMA")
    print(f"Bem-vindo ao {banco.nome}!")

    while True:
        print("\\n===== MENU PRINCIPAL =====")
        print("1 - Cadastrar cliente")
        print("2 - Abrir conta corrente")
        print("3 - Abrir conta poupança")
        print("4 - Listar contas")
        print("5 - Depositar")
        print("6 - Sacar")
        print("7 - Consultar rendimento")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()

        try:
            if opcao == "1":
                cliente = Cliente(
                    input("Nome: "),
                    input("CPF (11 dígitos): "),
                    input("E-mail: ")
                )
                banco.cadastrar_cliente(cliente)
                print("Cliente cadastrado com sucesso!")

            elif opcao in ("2", "3"):
                cpf = input("CPF do cliente: ").strip()
                cliente = next((c for c in banco.clientes if c.cpf == cpf), None)
                if cliente is None:
                    raise ValueError("Cliente não encontrado. Cadastre-o primeiro.")

                numero = input("Número da conta: ")
                saldo = ler_valor("Saldo inicial: R$ ")
                if opcao == "2":
                    conta = ContaCorrente(numero, cliente.nome, saldo)
                else:
                    conta = ContaPoupanca(numero, cliente.nome, saldo)
                banco.abrir_conta(cliente, conta)
                print("Conta aberta com sucesso!")

            elif opcao == "4":
                if not banco.contas:
                    print("Nenhuma conta cadastrada.")
                for conta in banco.contas:
                    print(conta)

            elif opcao in ("5", "6", "7"):
                conta = banco.buscar_conta(input("Número da conta: "))
                if opcao == "5":
                    conta.depositar(ler_valor("Valor do depósito: R$ "))
                    print("Depósito realizado.")
                elif opcao == "6":
                    conta.sacar(ler_valor("Valor do saque: R$ "))
                    print("Saque realizado.")
                else:
                    print(f"Rendimento calculado: R$ {conta.calcular_rendimento():.2f}")

            elif opcao == "0":
                print("Obrigado por utilizar o sistema.")
                break
            else:
                print("Opção inválida. Tente novamente.")

        except (ValueError, TypeError) as erro:
            print(f"Não foi possível concluir a operação: {erro}")


if __name__ == "__main__":
    executar()
