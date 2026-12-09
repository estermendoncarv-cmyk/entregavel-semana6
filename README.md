# Sistema Bancário em Python — Desafio Sprint 6

Projeto acadêmico desenvolvido para praticar Programação Orientada a Objetos (POO) em Python.

## Objetivo

Modelar um sistema bancário simples com clientes, contas correntes e contas poupança, aplicando abstração, encapsulamento, herança, polimorfismo, métodos especiais e tratamento de exceções.

## Requisitos implementados

- **Modelagem:** cinco classes (`Conta`, `ContaCorrente`, `ContaPoupanca`, `Cliente` e `Banco`).
- **Abstração:** `Conta` herda de `ABC` e declara `calcular_rendimento()` com `@abstractmethod`.
- **Herança:** `ContaCorrente` e `ContaPoupanca` herdam de `Conta`.
- **Construtores:** todas as classes possuem `__init__()`.
- **Representação:** todas as classes possuem `__str__()`; também foi implementado `__repr__()`.
- **Encapsulamento:** atributos privados e propriedades com validações.
- **Herança e `super()`:** as subclasses chamam `super().__init__()` para inicializar os atributos comuns.
- **Polimorfismo:** cada tipo de conta implementa `calcular_rendimento()` de maneira própria.
- **Métodos especiais:** `__str__`, `__repr__`, `__eq__` e `__lt__`.
- **Demonstração:** `demo.py` cria cinco clientes e dez contas, percorre uma lista heterogênea e demonstra o polimorfismo.
- **Exceções:** operações e entradas inválidas são tratadas com `try/except`.
- **Testes:** dez testes automatizados com `unittest`.

## Diagrama de classes

```mermaid
classDiagram
    class Conta {
        <<abstract>>
        -numero
        -titular
        -saldo
        +depositar(valor)
        +sacar(valor)
        +calcular_rendimento()* 
    }
    class ContaCorrente {
        -tarifa_mensal
        +calcular_rendimento()
    }
    class ContaPoupanca {
        -taxa_rendimento
        +calcular_rendimento()
    }
    class Cliente {
        -nome
        -cpf
        -email
        +adicionar_conta(conta)
    }
    class Banco {
        -nome
        -clientes
        -contas
        +cadastrar_cliente(cliente)
        +abrir_conta(cliente, conta)
        +buscar_conta(numero)
    }
    Conta <|-- ContaCorrente
    Conta <|-- ContaPoupanca
    Cliente "1" o-- "0..*" Conta : possui
    Banco "1" o-- "0..*" Cliente : cadastra
    Banco "1" o-- "0..*" Conta : administra
```

## Decisões de modelagem: herança e composição

A **herança** foi utilizada porque conta corrente e conta poupança são tipos de conta e compartilham número, titular, saldo, depósito e saque. A classe abstrata `Conta` concentra esse comportamento comum e exige que cada subtipo implemente seu cálculo de rendimento.

A **composição/associação** foi utilizada para representar relações entre objetos: um cliente mantém uma lista de suas contas e o banco mantém listas de clientes e contas. Cliente e conta são objetos independentes, mas se relacionam durante o uso do sistema.

## Validações com `@property`

- Nome de cliente e titular não podem ficar vazios ou ter menos de dois caracteres.
- CPF deve conter 11 dígitos.
- E-mail deve possuir formato básico válido.
- Número da conta não pode ficar vazio.
- Saldo inicial não pode ser negativo.
- Depósitos e saques devem ser maiores que zero.
- Saque não pode ultrapassar o saldo disponível.
- Tarifa não pode ser negativa.
- Taxa de rendimento deve estar entre 0 e 1.

As propriedades protegem os atributos e impedem que valores inválidos sejam atribuídos diretamente.

## Como executar

É necessário ter Python 3 instalado. O projeto utiliza apenas a biblioteca padrão do Python, portanto não exige instalação de dependências externas.

No terminal, entre na pasta do projeto e execute:

```bash
python main.py
```

Para executar a demonstração com dez contas e polimorfismo:

```bash
python demo.py
```

Para executar os testes:

```bash
python -m unittest discover -s tests -v
```

## Exemplos de uso

```python
from conta_poupanca import ContaPoupanca

conta = ContaPoupanca("CP010", "Joana Lima", 1000)
conta.depositar(200)
conta.sacar(50)

print(conta)
print(f"Rendimento: R$ {conta.calcular_rendimento():.2f}")
```

## Estrutura do projeto

```text
sistema_bancario_poo/
├── banco.py
├── cliente.py
├── conta.py
├── conta_corrente.py
├── conta_poupanca.py
├── demo.py
├── main.py
├── requirements.txt
├── README.md
└── tests/
    └── test_sistema.py
```

## Observação acadêmica

Este é um projeto didático. O cálculo da poupança utiliza uma taxa configurável simplificada e não representa o cálculo oficial de rendimento bancário. O sistema não realiza operações financeiras reais.
