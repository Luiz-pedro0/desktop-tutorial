
import tkinter as tk

# Configuração da janela
janela = tk.Tk()
janela.title("Minha Calculadora")
janela.geometry("320x430")
janela.resizable(False, False)

# Estado da calculadora
estado = {
    "primeiro": None,
    "operacao": None,
    "novo_numero": True
}

visor = tk.StringVar(value="0")


def digitar(valor):
    atual = visor.get()

    if estado["novo_numero"]:
        visor.set("0" if valor == "." else valor)
        estado["novo_numero"] = False

    elif valor == "." and "." in atual:
        return

    elif atual == "0" and valor != ".":
        visor.set(valor)

    else:
        visor.set(atual + valor)


def escolher_operacao(op):
    estado["primeiro"] = float(visor.get())
    estado["operacao"] = op
    estado["novo_numero"] = True


def calcular():
    if estado["operacao"] is None:
        return

    primeiro = estado["primeiro"]
    segundo = float(visor.get())
    op = estado["operacao"]

    if op == "+":
        resultado = primeiro + segundo
    elif op == "-":
        resultado = primeiro - segundo
    elif op == "*":
        resultado = primeiro * segundo
    elif op == "/":
        if segundo == 0:
            visor.set("Erro")
            estado["operacao"] = None
            estado["novo_numero"] = True
            return
        resultado = primeiro / segundo

    visor.set(str(resultado))
    estado["operacao"] = None
    estado["novo_numero"] = True


def limpar():
    visor.set("0")
    estado["primeiro"] = None
    estado["operacao"] = None
    estado["novo_numero"] = True


# Visor
entrada = tk.Entry(
    janela,
    textvariable=visor,
    font=("Arial", 25),
    justify="right",
    state="readonly"
)
entrada.pack(fill="x", padx=10, pady=20, ipady=10)

# Botão de limpar
botao_limpar = tk.Button(
    janela,
    text="C",
    font=("Arial", 18),
    command=limpar
)
botao_limpar.pack(fill="x", padx=10, pady=5)

# Botões da calculadora
botoes = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

quadro = tk.Frame(janela)
quadro.pack(expand=True, fill="both", padx=10, pady=10)

for linha, botoes_linha in enumerate(botoes):
    for coluna, texto in enumerate(botoes_linha):

        if texto in ["+", "-", "*", "/"]:
            comando = lambda op=texto: escolher_operacao(op)

        elif texto == "=":
            comando = calcular

        else:
            comando = lambda valor=texto: digitar(valor)

        botao = tk.Button(
            quadro,
            text=texto,
            font=("Arial", 20),
            command=comando
        )

        botao.grid(
            row=linha,
            column=coluna,
            sticky="nsew",
            padx=3,
            pady=3
        )

for i in range(4):
    quadro.columnconfigure(i, weight=1)
    quadro.rowconfigure(i, weight=1)

# Iniciar programa
janela.mainloop()
