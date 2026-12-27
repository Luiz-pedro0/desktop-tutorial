def carregar_historico():
    try:
        with open("historico.txt", "r", encoding="utf-8") as arquivo:
            return arquivo.read().splitlines()

    except FileNotFoundError:
        return []


def salvar_historico(historico):
    with open("historico.txt", "w", encoding="utf-8") as arquivo:
        for conta in historico:
            arquivo.write(conta + "\n")


def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    return a / b


historico = carregar_historico()


while True:

    print("===== CALCULADORA =====")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Ver histórico")
    print("6 - Sair")
    print("7 - Apagar histórico")

    operacao = input("Escolha uma opção: ")

    if operacao == "6":
        print("Calculadora encerrada!")
        break

    elif operacao == "5":
        print("===== HISTÓRICO =====")

        if len(historico) == 0:
            print("Nenhuma operação realizada.")

        else:
            for conta in historico:
                print(conta)
    elif operacao == "7":
                historico.clear()
                salvar_historico(historico)
                print("Histórico apagado!")

    elif operacao in ["1", "2", "3", "4"]:

        try:
            numero1 = float(input("Digite o primeiro número: "))
            numero2 = float(input("Digite o segundo número: "))

        except ValueError:
            print("Erro! Digite apenas números.")
            continue

        if operacao == "1":
            resultado = somar(numero1, numero2)
            simbolo = "+"

        elif operacao == "2":
            resultado = subtrair(numero1, numero2)
            simbolo = "-"

        elif operacao == "3":
            resultado = multiplicar(numero1, numero2)
            simbolo = "*"

        elif operacao == "4":
            if numero2 == 0:
                print("Erro: não é possível dividir por zero!")
                continue

            resultado = dividir(numero1, numero2)
            simbolo = "/"

        print("Resultado:", resultado)

        conta = f"{numero1} {simbolo} {numero2} = {resultado}"

        historico.append(conta)
        salvar_historico(historico)

    else:
        print("Opção inválida!")