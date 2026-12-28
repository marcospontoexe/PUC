"""Troca rótulos em três figuras antigas (as da raiz), cujos scripts originais se perderam.

Em vez de redesenhar a figura, apaga só a faixa do rótulo com a cor do fundo e escreve o texto novo com a mesma
fonte (DejaVu Sans, pelo matplotlib, que desenhou as originais), cor, altura e posição. O tamanho da fonte sai da largura do texto antigo.
Uso: python rotulos_antigos.py <pasta com os PNGs originais> <pasta de saída>
Rodar sempre sobre os originais: sobre uma figura já trocada, a medida da fonte sai errada e o script para.
"""
import sys
from pathlib import Path

import numpy as np
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from PIL import Image

# figura, caixa do texto antigo (x0, y0, x1, y1), cor do texto, peso da fonte, texto antigo, texto novo
TROCAS = [
    ("arquitetura_rnt.png", (90, 691, 663, 706), (127, 140, 141), "normal",
     "arquitetura típica da disciplina, com os parâmetros conferidos no Keras",
     "rede de exemplo da seção 6.7.1, com os parâmetros conferidos no Keras"),
    ("voronoi_rnc.png", (949, 188, 1470, 205), (82, 81, 78), "normal",
     "o atributo 1 passa a ser medido numa unidade 3× maior",
     "os valores do atributo 1 são multiplicados por 3"),
    ("celula_lstm.png", (61, 82, 1182, 101), (127, 140, 141), "normal",
     "os quatro portões, a esteira da memória de longo prazo, e por que essa arquitetura resolve o vanishing gradient",
     "os quatro portões, a esteira da memória de longo prazo, e por que essa arquitetura reduz o vanishing gradient"),
    ("celula_lstm.png", (1149, 485, 1492, 504), (27, 40, 56), "bold",
     "Por que resolve o vanishing", "Por que reduz o vanishing"),
]


def desenha(texto, pontos, peso, cor, fundo, dpi, larg=1400, alt=60):
    """Desenha o texto numa tira com a cor de fundo da figura e devolve os pixels (sempre na mesma linha de base)."""
    fig = Figure(figsize=(larg / dpi, alt / dpi), dpi=dpi, facecolor=[c / 255 for c in fundo])
    tela = FigureCanvasAgg(fig)
    fig.text(20 / larg, 20 / alt, texto, fontsize=pontos, fontweight=peso, color=[c / 255 for c in cor],
             family="DejaVu Sans", va="baseline", ha="left")
    tela.draw()
    return np.asarray(tela.buffer_rgba())[..., :3].astype(int)


def caixa(a, fundo):
    """Menor retângulo com tinta: x0, y0, x1, y1."""
    ys, xs = np.where(np.abs(a - np.array(fundo)).sum(2) > 40)
    return xs.min(), ys.min(), xs.max(), ys.max()


def main(origem, saida):
    abertas = {}
    for nome, (x0, y0, x1, y1), cor, peso, antigo, novo in TROCAS:
        if nome not in abertas:
            im = Image.open(Path(origem) / nome)
            abertas[nome] = [np.asarray(im.convert("RGBA")).copy(), round(im.info["dpi"][0])]
        a, dpi = abertas[nome]
        fundo = tuple(int(v) for v in a[y0 - 2, x0 - 3, :3])

        # tamanho da fonte: o que dá ao texto antigo a largura medida na figura
        def erro(pt):
            c = caixa(desenha(antigo, pt, peso, cor, fundo, dpi), fundo)
            return abs((c[2] - c[0]) - (x1 - x0))
        pontos = min(np.arange(8, 18.1, 0.25), key=erro)

        # prova: o texto antigo, redesenhado, tem de cair em cima do que já está na figura
        velho = desenha(antigo, pontos, peso, cor, fundo, dpi)
        c = caixa(velho, fundo)
        dx, dy = x0 - c[0], y0 - c[1]
        dif = np.abs(velho[c[1]:c[3] + 1, c[0]:c[2] + 1] - a[c[1] + dy:c[3] + dy + 1, c[0] + dx:c[2] + dx + 1, :3]).mean()
        print(f"{nome}: fonte {pontos:.2f} pt, diferença média ao redesenhar o antigo {dif:.2f} de 255")
        if dif > 5:
            sys.exit("o rótulo antigo não está onde se esperava; nada foi gravado")

        a[y0 - 2:y1 + 3, x0 - 2:x1 + 3, :3] = fundo
        tira = desenha(novo, pontos, peso, cor, fundo, dpi)
        n = caixa(tira, fundo)
        a[n[1] + dy:n[3] + dy + 1, n[0] + dx:n[2] + dx + 1, :3] = tira[n[1]:n[3] + 1, n[0]:n[2] + 1]
    for nome, (a, dpi) in abertas.items():
        Image.fromarray(a.astype(np.uint8), "RGBA").save(Path(saida) / nome, dpi=(dpi, dpi))


if __name__ == "__main__":
    main(*sys.argv[1:3])
