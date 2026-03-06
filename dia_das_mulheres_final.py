import tkinter as tk
import random

# Mensagens
mensagens = [
    "Sua força e coragem inspiram o mundo! 🌸",
    "Hoje celebramos sua importância e conquistas! 💐",
    "Mulheres transformam o mundo todos os dias! ✨",
    "Que seu dia seja cheio de respeito e reconhecimento! 🌷",
]

# Função da mensagem
def mostrar_mensagem():
    nome = entrada_nome.get()

    if nome == "":
        resultado.config(text="Digite um nome para homenagear.")
    else:
        frase = random.choice(mensagens)
        resultado.config(text=f"🌸 Feliz Dia das Mulheres, {nome}! 🌸\n\n{frase}")

# Criar animação das flores
def criar_flores():
    for i in range(15):
        x = random.randint(0, 400)
        y = random.randint(-200, 0)
        flor = canvas.create_text(x, y, text="🌸", font=("Arial", 20))
        flores.append(flor)

# Animar flores caindo
def animar_flores():
    for flor in flores:
        canvas.move(flor, 0, 3)
        pos = canvas.coords(flor)

        if pos[1] > 200:
            x = random.randint(0, 400)
            canvas.coords(flor, x, -10)

    janela.after(50, animar_flores)

# Janela
janela = tk.Tk()
janela.title("Homenagem - Dia das Mulheres")
janela.geometry("420x400")
janela.configure(bg="#ffc0cb")

# Título
titulo = tk.Label(
    janela,
    text="💐 Dia Internacional das Mulheres 💐",
    font=("Arial", 16, "bold"),
    bg="#ffc0cb"
)
titulo.pack(pady=10)

# Entrada
entrada_nome = tk.Entry(janela, font=("Arial", 12))
entrada_nome.pack(pady=5)

# Botão
botao = tk.Button(
    janela,
    text="Mostrar Homenagem",
    command=mostrar_mensagem,
    bg="#ff69b4",
    fg="white",
    font=("Arial", 11, "bold")
)
botao.pack(pady=10)

# Mensagem
resultado = tk.Label(
    janela,
    text="",
    wraplength=350,
    bg="#ffc0cb",
    font=("Arial", 11)
)
resultado.pack(pady=5)

# Canvas para animação
canvas = tk.Canvas(janela, width=400, height=200, bg="#ffc0cb", highlightthickness=0)
canvas.pack()

# Lista de flores
flores = []

criar_flores()
animar_flores()

janela.mainloop()