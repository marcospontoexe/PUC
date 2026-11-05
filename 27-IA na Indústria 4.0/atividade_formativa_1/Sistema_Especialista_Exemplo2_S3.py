import tkinter as tk
from tkinter import messagebox
import pandas as pd

# Criando a interface gráfica
root = tk.Tk()
root.title("Diagnóstico Automotivo")

# Lendo a base de conhecimento a partir do arquivo Excel
base_conhecimento = pd.read_excel("Base1_S3.xlsx")

# Obtendo os nomes das variáveis de entrada a partir das colunas do Excel 
nomes_variaveis_entrada = base_conhecimento.columns[:3]

# Criando variáveis de controle para as caixas de seleção das variáveis de entrada
variaveis_entrada = {coluna: tk.IntVar() for coluna in nomes_variaveis_entrada}

# Função para mostrar uma mensagem com o diagnóstico
def mostrar_diagnostico():
    sintomas = {
        variavel: var.get() for variavel, var in variaveis_entrada.items()
    }

    diagnosticos = []
    for problema, regra in base_conhecimento.iterrows():
        condição = all(regra[variavel] == sintomas[variavel] for variavel in variaveis_entrada.keys())
        if condição:
            # Obtendo os textos dos diagnósticos
            diagnosticos.extend(regra[3:][regra[3:] == 1].index)

    if diagnosticos:
        diagnostico = "Diagnóstico: " + ", ".join(diagnosticos)
        messagebox.showinfo("Diagnóstico", diagnostico)
    else:
        diagnostico = "Nenhum problema identificado."
        messagebox.showinfo("Diagnóstico", diagnostico)

# Adicionando um título
titulo = tk.Label(root, text="Selecione os sintomas do carro:")
titulo.pack(pady=10)

# Criando um quadro (frame) para agrupar os elementos
frame = tk.Frame(root)
frame.pack(padx=60, pady=20)

# Criando caixas de seleção para os sintomas a partir dos nomes das variáveis de entrada
check_boxes = []
for variavel, var in variaveis_entrada.items():
    check_box = tk.Checkbutton(frame, text=variavel, variable=var)
    check_box.grid(row=nomes_variaveis_entrada.get_loc(variavel), column=0, sticky="w")
    check_boxes.append(check_box)

# Botão para realizar o diagnóstico
botao_diagnostico = tk.Button(frame, text="Realizar Diagnóstico", command=mostrar_diagnostico)
botao_diagnostico.grid(row=len(nomes_variaveis_entrada), column=0, pady=10)

# Iniciando a interface
root.mainloop()