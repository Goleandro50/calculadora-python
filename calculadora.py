"""
Calculadora Python com operações matemáticas básicas e avançadas.
"""

import math
from typing import Callable


OPERACOES: dict[str, tuple[str, Callable[..., float]]] = {
    "1": ("Adição (+)", lambda a, b: a + b),
    "2": ("Subtração (-)", lambda a, b: a - b),
    "3": ("Multiplicação (*)", lambda a, b: a * b),
    "4": ("Divisão (/)", lambda a, b: a / b),
    "5": ("Divisão inteira (//)", lambda a, b: a // b),
    "6": ("Módulo (%)", lambda a, b: a % b),
    "7": ("Potência (**)", lambda a, b: a ** b),
    "8": ("Raiz quadrada (√)", lambda a, _: math.sqrt(a)),
    "9": ("Raiz cúbica", lambda a, _: a ** (1 / 3)),
    "10": ("Fatorial (!)", lambda a, _: math.factorial(int(a))),
    "11": ("Seno (sin)", lambda a, _: math.sin(math.radians(a))),
    "12": ("Cosseno (cos)", lambda a, _: math.cos(math.radians(a))),
    "13": ("Tangente (tan)", lambda a, _: math.tan(math.radians(a))),
    "14": ("Logaritmo natural (ln)", lambda a, _: math.log(a)),
    "15": ("Logaritmo base 10 (log)", lambda a, _: math.log10(a)),
    "16": ("Valor absoluto (|x|)", lambda a, _: abs(a)),
    "17": ("Arredondar", lambda a, _: round(a)),
}


def ler_numero(mensagem: str) -> float:
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número válido.")


def exibir_menu() -> None:
    print("\n" + "=" * 45)
    print("       CALCULADORA PYTHON")
    print("=" * 45)
    for chave, (descricao, _) in OPERACOES.items():
        print(f"  {chave:>2}. {descricao}")
    print("   0. Sair")
    print("=" * 45)


def operacao_precisa_segundo_numero(opcao: str) -> bool:
    return opcao in {"1", "2", "3", "4", "5", "6", "7"}


def executar_operacao(opcao: str) -> None:
    descricao, funcao = OPERACOES[opcao]
    print(f"\n--- {descricao} ---")

    a = ler_numero("Digite o primeiro número: ")

    if operacao_precisa_segundo_numero(opcao):
        b = ler_numero("Digite o segundo número: ")
        try:
            resultado = funcao(a, b)
        except ZeroDivisionError:
            print("Erro: divisão por zero não é permitida.")
            return
        except ValueError as erro:
            print(f"Erro: {erro}")
            return
    else:
        try:
            resultado = funcao(a, 0)
        except ValueError as erro:
            print(f"Erro: {erro}")
            return

    print(f"\nResultado: {resultado}")


def main() -> None:
    print("Bem-vindo à Calculadora Python!")

    while True:
        exibir_menu()
        opcao = input("\nEscolha uma operação: ").strip()

        if opcao == "0":
            print("\nEncerrando a calculadora. Até logo!")
            break

        if opcao not in OPERACOES:
            print("Opção inválida. Tente novamente.")
            continue

        executar_operacao(opcao)


if __name__ == "__main__":
    main()
