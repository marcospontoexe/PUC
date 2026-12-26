# Estilo comum das figuras: cores, painéis, caixas, setas e neurônios. Unidade dos desenhos: 0,1 polegada.
import os, json
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle
AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.environ.get('DESTINO_FIGURAS', os.path.join(AQUI, '..', '..', 'figuras'))
TINTA, SEC, GRADE, EIXO = '#1b2a3a', '#5f6b78', '#e4e8ee', '#b9c1cb'
AZUL, LARANJA, VERDE = '#257de0', '#f47230', '#00b894'          # dados indo / erro voltando / resultado
AZUL_C, LARANJA_C, VERDE_C, CINZA_C = '#e3effc', '#fdeadf', '#dcf5ef', '#edf0f4'
PAINEL, BORDA = '#f7f9fc', '#d8dee8'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'text.color': TINTA, 'axes.edgecolor': EIXO, 'axes.labelcolor': SEC,
    'xtick.color': SEC, 'ytick.color': SEC, 'font.size': 10, 'axes.linewidth': .8, 'lines.solid_capstyle': 'round'})
def num(v, c=2, sinal=False):
    s = f'{v:+.{c}f}' if sinal else f'{v:.{c}f}'
    if float(s) == 0: s = s.replace('-', '').replace('+', '')
    return s.replace('.', ',').replace('-', '−')
def tela(W, H, titulo, sub):
    fig = plt.figure(figsize=(W, H), facecolor='white'); ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, W*10), ylim=(0, H*10)); ax.axis('off'); ax.set_zorder(0)
    ax.text(3, H*10-3.6, titulo, fontsize=19, weight='bold', va='center'); ax.text(3, H*10-7, sub, fontsize=11.5, color=SEC, va='center')
    return fig, ax
def painel(ax, x, y, w, h, tit=None, sub=None):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0,rounding_size=1', fc=PAINEL, ec=BORDA, lw=1.1, zorder=.5))
    if tit: ax.text(x+2, y+h-2.4, tit, fontsize=12, weight='bold', va='center')
    if sub: ax.text(x+2, y+h-4.9, sub, fontsize=9.6, color=SEC, va='center')
def caixa(ax, cx, cy, w, h, txt, cor=AZUL, fundo=AZUL_C, fs=10, weight='normal', z=3, ls='-', **k):
    ax.add_patch(FancyBboxPatch((cx-w/2, cy-h/2), w, h, boxstyle='round,pad=0,rounding_size=.8', fc=fundo, ec=cor, lw=1.5, zorder=z, ls=ls))
    return ax.text(cx, cy, txt, ha='center', va='center', fontsize=fs, weight=weight, zorder=z+1, **k)
def seta(ax, a, b, cor=SEC, lw=1.6, rad=0, z=2, estilo='-|>', ls='-', ms=12):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=estilo, mutation_scale=ms, color=cor, lw=lw, zorder=z, ls=ls,
        connectionstyle=f'arc3,rad={rad}', shrinkA=0, shrinkB=0))
def no(ax, x, y, r=2.4, txt='', cor=AZUL, fundo=AZUL_C, fs=10, z=4, **k):
    ax.add_patch(Circle((x, y), r, fc=fundo, ec=cor, lw=1.6, zorder=z)); ax.text(x, y, txt, ha='center', va='center', fontsize=fs, zorder=z+1, **k)
def grafico(fig, W, H, x, y, w, h, grade='y'):
    a = fig.add_axes([x/(W*10), y/(H*10), w/(W*10), h/(H*10)], facecolor='none'); a.set_zorder(3)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
    if grade: a.grid(axis=grade, color=GRADE, lw=.8); a.set_axisbelow(True)
    a.tick_params(length=0, labelsize=9); return a
def virgula(a, c=1, eixos='xy'):
    f = matplotlib.ticker.FuncFormatter(lambda v, _: num(v, c))
    if 'x' in eixos: a.xaxis.set_major_formatter(f)
    if 'y' in eixos: a.yaxis.set_major_formatter(f)
def salva(fig, nome):
    os.makedirs(SAIDA, exist_ok=True); fig.savefig(os.path.join(SAIDA, nome), dpi=150, facecolor='white'); plt.close(fig); print(nome)
def dados(nome='numeros.json'): return json.load(open(os.path.join(AQUI, nome)))
