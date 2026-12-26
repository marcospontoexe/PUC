# Figuras das seções 2.5, 2.6, 2.7 (vale da perda e otimizadores), 2.10 (derivada da ativação, taxa de aprendizado, Adam e RMSprop) e 2.11 (L1 e L2).
from estilo import *
import numpy as np
D = dados(); sig = lambda z: 1/(1+np.exp(-z))
def ponto(a, x, y, c=AZUL, **k): a.plot(x, y, 'o', color=c, ms=8, mec='white', mew=1.5, zorder=5, clip_on=False, **k)

# ---- 2.5
def ativacao():
    W, H = 11.6, 7.5; fig, ax = tela(W, H, 'As quatro funções de ativação', 'as três primeiras agem em um neurônio; a softmax olha a camada de saída inteira'); x = np.linspace(-5, 5, 400)
    P = [(3, 34, 'ReLU', 'corta os negativos, repassa os positivos'), (59, 34, 'Sigmoid', 'espreme tudo entre 0 e 1'), (3, 2.5, 'Tangente hiperbólica (tanh)', 'espreme tudo entre −1 e 1'), (59, 2.5, 'Softmax', 'transforma a camada em probabilidades que somam 1')]
    for px, py, t, s in P: painel(ax, px, py, 54, 29.5, t, s)
    for (px, py, *_), y, lim, tk in ((P[0], np.maximum(x, 0), (-.5, 5.4), [0, 2, 4]), (P[1], sig(x), (-.08, 1.12), [0, .5, 1]), (P[2], np.tanh(x), (-1.2, 1.25), [-1, 0, 1])):
        a = grafico(fig, W, H, px+7, py+5, 43, 17); a.plot(x, y, color=AZUL, lw=2); a.set(xlim=(-5, 5), ylim=lim, yticks=tk); a.set_xlabel('soma ponderada z', fontsize=9, labelpad=1); a.axvline(0, color=EIXO, lw=.8)
        a.set_yticklabels([num(v, 1 if v == .5 else 0) for v in tk]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0))
        if t0 := {0: 1, 1: 2}.get([P[0][:2], P[1][:2]].index((px, py)) if (px, py) in (P[0][:2], P[1][:2]) else 9):
            if t0 == 1:
                ponto(a, -2, 0); ponto(a, 3, 3); a.text(-2, .45, 'z = −2 vira 0', ha='center', fontsize=9.2); a.text(2.75, 3.3, 'z = 3 continua 3', ha='right', fontsize=9.2)
            else:
                ponto(a, 0, .5); ponto(a, 4, sig(4)); a.text(.35, .42, 'z = 0 vira 0,5', fontsize=9.2, va='center'); a.text(3.9, .84, 'z = 4 vira 0,98', ha='center', fontsize=9.2, va='center')
        else:
            ponto(a, -2, np.tanh(-2)); ponto(a, 1, np.tanh(1)); a.text(-4.8, -.68, 'z = −2 vira −0,96', ha='left', fontsize=9.2, va='center'); a.text(1.3, .62, 'z = 1 vira 0,76', fontsize=9.2, va='center')
    l = np.array([2, 1, .1]); p = np.exp(l)/np.exp(l).sum(); print('softmax', p.round(3)); px, py = 59, 2.5
    ax.text(px+9, py+20.5, 'soma z', fontsize=9.4, color=SEC, ha='center', va='center'); ax.text(px+21, py+20.5, 'probabilidade', fontsize=9.4, color=SEC, va='center')
    for i, (n, z, q) in enumerate(zip('ABC', l, p)):
        y = py+16.4-i*5; caixa(ax, px+9, y, 9, 3.4, num(z, 1), SEC, 'white', fs=9.6); seta(ax, (px+14, y), (px+19, y), ms=10); w = 19*q/.7
        ax.add_patch(Rectangle((px+21, y-1.2), w, 2.4, fc=AZUL, ec='none', zorder=3)); ax.text(px+22+w, y, f'classe {n}: {num(100*q, 1)}%', fontsize=9.6, va='center')
    ax.text(px+27, py+2.2, '65,9% + 24,2% + 9,9% = 100%', ha='center', fontsize=9.6, color=SEC, va='center'); salva(fig, 'funcoes_ativacao.png')

# ---- 2.6
def perdas():
    W, H = 11.6, 6.0; fig, ax = tela(W, H, 'Quanto cada função de perda castiga o erro', 'quanto mais alto, pior a nota que a previsão recebe'); w = 35.6
    T = [('Regressão: MSE e MAE', 'um erro isolado'), ('Entropia cruzada binária', 'cada amostra usa só uma das duas linhas'), ('Entropia cruzada', 'só conta a chance dada à classe certa')]
    for i, (t, s) in enumerate(T): painel(ax, 3+i*(w+1.6), 2.5, w, 47.5, t, s)
    def legenda(x, itens):                                    # traço colorido + o que a linha representa
        for k, (c, s) in enumerate(itens):
            y = 41.2-k*2.9; ax.plot([x, x+3], [y, y], color=c, lw=2.6, zorder=4); ax.text(x+4, y, s, fontsize=9.6, va='center')
    legenda(5, [(AZUL, 'MSE: o erro ao quadrado'), (LARANJA, 'MAE: o erro sem o sinal')])
    a = grafico(fig, W, H, 9.5, 9.5, 27, 25); e = np.linspace(-3, 3, 200); a.plot(e, e**2, color=AZUL, lw=2); a.plot(e, abs(e), color=LARANJA, lw=2)
    ponto(a, 3, 9); ponto(a, 3, 3, LARANJA); a.set(xlim=(-3, 3), ylim=(0, 9.6), xlabel='erro (previsto − real)', yticks=[0, 3, 6, 9], xticks=[-3, -2, -1, 0, 1, 2, 3]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0))
    a.text(2.35, 8.7, '3² = 9', fontsize=9.4, ha='right', va='center'); a.text(3, 1.6, '3', fontsize=9.4, ha='center', va='center')
    # entropia cruzada binária: uma linha para cada resposta certa possível
    legenda(42.2, [(AZUL, 'a resposta certa é 1: perda = −ln(ŷ)'), (LARANJA, 'a resposta certa é 0: perda = −ln(1 − ŷ)')])
    a = grafico(fig, W, H, 46.7, 9.5, 27, 25); p = np.linspace(.006, .994, 400); a.plot(p, -np.log(p), color=AZUL, lw=2); a.plot(p, -np.log(1-p), color=LARANJA, lw=2)
    a.set(xlim=(0, 1), ylim=(0, 5), xlabel='previsão ŷ (a chance dada ao 1)', xticks=[0, .5, .9, 1]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0 if v in (0, 1) else 1))
    a.plot([.9, .9], [0, -np.log(.1)], color=SEC, lw=1, ls=(0, (3, 3)), zorder=2); ponto(a, .9, -np.log(.9)); ponto(a, .9, -np.log(.1), LARANJA)
    a.text(.84, -np.log(.1)+.12, num(-np.log(.1)), fontsize=9.6, ha='right', va='center'); a.text(.84, .5, num(-np.log(.9)), fontsize=9.6, ha='right', va='center')
    # entropia cruzada: as barras mostram os mesmos números que entram na conta
    x0 = 77.4; pr = [.659, .242, .099]; ax.text(x0+2, 41.2, 'chance que a rede deu a cada classe:', fontsize=9.6, va='center')
    for i, (n, q) in enumerate(zip('ABC', pr)):
        y = 36-i*5.2; ax.text(x0+3.6, y, f'classe {n}', fontsize=9.6, va='center'); ax.add_patch(Rectangle((x0+12, y-1.2), 15*q/.659, 2.4, fc=AZUL if i == 0 else EIXO, ec='none', zorder=3)); ax.text(x0+13+15*q/.659, y, num(q, 3), fontsize=9.6, va='center')
    ax.text(x0+w/2, 17.2, 'se a certa é A:\nperda = −ln(0,659) = '+num(-np.log(.659)), ha='center', va='center', fontsize=9.8, linespacing=1.5, weight='bold')
    ax.text(x0+w/2, 9.4, 'se a certa fosse C:\nperda = −ln(0,099) = '+num(-np.log(.099)), ha='center', va='center', fontsize=9.8, linespacing=1.5); salva(fig, 'funcoes_perda.png')

# ---- 2.7: o terreno da perda, antes dos otimizadores
def vale():
    from matplotlib.colors import LinearSegmentedColormap
    W, H = 11.6, 6.3; fig, ax = tela(W, H, 'O vale da perda numa rede de dois pesos', 'perda = (peso 1² + 15 × peso 2²) ÷ 2; a estrela é o fundo, onde a perda é zero'); w = 35.6
    T = [('1. O terreno', 'a altura é a perda'), ('2. O mesmo terreno visto de cima', 'cada curva junta os pontos com a mesma perda'), ('3. A subida a partir do fundo', 'mudando um peso de cada vez')]
    for i, (t, s) in enumerate(T): painel(ax, 3+i*(w+1.6), 2.5, w, 50.5, t, s)
    f = lambda a, b: (a**2 + 15*b**2)/2; niveis = [.3, 1.5, 4, 8, 14, 22]; cz = '#aeb8c4'
    # 1. o vale em três dimensões, desenhado nível por nível até a perda 14
    a = fig.add_axes([0.6/116, 10.5/63, 37/116, 38/63], projection='3d', facecolor='none', computed_zorder=False); a.set_zorder(3)
    L, th = np.meshgrid(np.linspace(0, 14, 60), np.linspace(0, 2*np.pi, 160)); X, Y = np.sqrt(2*L)*np.cos(th), np.sqrt(2*L/15)*np.sin(th)
    a.plot_surface(X, Y, L, cmap=LinearSegmentedColormap.from_list('azul', ['#d3e5fa', '#8fbdf0']), rcount=60, ccount=160, lw=0, antialiased=False, alpha=.75, zorder=1); c = np.linspace(0, 2*np.pi, 200)
    for n in niveis[:-1]: a.plot(np.sqrt(2*n)*np.cos(c), np.sqrt(2*n/15)*np.sin(c), n, color=TINTA if n == 8 else '#8793a1', lw=2.2 if n == 8 else 1, zorder=3)
    a.plot([0], [0], [0], '*', color=VERDE, ms=15, mec='white', mew=1, zorder=5)
    for x, y, s in ((-4, 0, 'P'), (-1, 1, 'Q')): a.plot([x], [y], [8], 'o', color=TINTA, ms=8, mec='white', mew=1.4, zorder=6); a.text(x, y, 9.3, s, fontsize=10, weight='bold', ha='center', va='center', zorder=7)
    a.set(xlim=(-5.3, 5.3), ylim=(-1.5, 1.5), zlim=(0, 14), xticks=[-4, 0, 4], yticks=[-1, 0, 1], zticks=[0, 4, 8, 14]); a.view_init(26, -58); a.set_box_aspect((1.75, 1, 1), zoom=.86)
    for e in (a.xaxis, a.yaxis, a.zaxis): e.set_pane_color((1, 1, 1, 0)); e._axinfo['grid'].update(color=GRADE, linewidth=.7); e.line.set_color(EIXO); e.set_major_formatter(lambda v, _: num(v, 0))
    a.tick_params(labelsize=8.4, pad=-2); a.set_xlabel('peso 1', fontsize=9, labelpad=-4); a.set_ylabel('peso 2', fontsize=9, labelpad=-5)
    ax.text(3+w/2, 7.4, 'a linha escura corta o vale\nna altura em que a perda é 8', ha='center', va='center', fontsize=9.6, linespacing=1.45)
    # 2. o mapa: mesmos limites e mesmas curvas da figura dos otimizadores
    a = grafico(fig, W, H, 46, 17, 28.3, 28, None); g1, g2 = np.meshgrid(np.linspace(-4.8, 2.2, 400), np.linspace(-2, 2, 300)); Z = f(g1, g2)
    a.contour(g1, g2, Z, levels=[n for n in niveis if n != 8], colors=cz, linewidths=1); a.contour(g1, g2, Z, levels=[8], colors=TINTA, linewidths=2)
    for n in niveis[1:]: a.text(1.35, np.sqrt(max(2*n-1.35**2, 0)/15), num(n, 1 if n == 1.5 else 0), fontsize=8.8, ha='center', va='center', weight='bold' if n == 8 else 'normal', bbox=dict(fc=PAINEL, ec='none', pad=1), zorder=4)
    a.plot(0, 0, '*', color=VERDE, ms=16, mec='white', mew=1, zorder=5)
    # um passo de tamanho 1 em cada peso, com as cores do painel 3
    for q, c in (((1, 0), AZUL), ((0, 1), LARANJA)): a.annotate('', q, (0, 0), arrowprops=dict(arrowstyle='-|>', color=c, lw=2.2, shrinkA=0, shrinkB=0), zorder=4)
    for x, y, s, dx, dy, ha in ((-4, 0, 'P', .28, 0, 'left'), (-1, 1, 'Q', 0, -.27, 'center')): ponto(a, x, y, TINTA); a.text(x+dx, y+dy, s, fontsize=10, weight='bold', ha=ha, va='center')
    a.set(xlim=(-4.8, 2.2), ylim=(-2, 2), xticks=[-4, -2, 0, 2], yticks=[-1, 0, 1]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0)); a.yaxis.set_major_formatter(lambda v, _: num(v, 0)); a.set_xlabel('peso 1', fontsize=9, labelpad=0); a.set_ylabel('peso 2', fontsize=9, labelpad=0)
    ax.text(40.2+w/2, 7.4, 'P (−4; 0):  (16 + 15 × 0) ÷ 2 = 8\nQ (−1; 1):  (1 + 15 × 1) ÷ 2 = 8', ha='center', va='center', fontsize=9.6, linespacing=1.45); assert f(-4, 0) == f(-1, 1) == 8
    # 3. dois cortes do vale, um em cada direção
    a = grafico(fig, W, H, 82.5, 17, 27.5, 28); d = np.linspace(-2, 2, 300); a.plot(d, f(0, d), color=LARANJA, lw=2.2); a.plot(d, f(d, 0), color=AZUL, lw=2.2); a.plot([1, 1], [0, 7.5], color=SEC, lw=1, ls=(0, (3, 3)), zorder=2)
    ponto(a, 1, f(0, 1), LARANJA); ponto(a, 1, f(1, 0)); a.plot(0, 0, '*', color=VERDE, ms=16, mec='white', mew=1, zorder=5, clip_on=False)
    a.set(xlim=(-2, 2), ylim=(0, 10), xticks=[-2, -1, 0, 1, 2], yticks=[0, 2.5, 5, 7.5, 10]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0)); a.yaxis.set_major_formatter(lambda v, _: num(v, 0 if v in (0, 5, 10) else 1)); a.set_xlabel('quanto o peso se afastou do fundo', fontsize=9, labelpad=1); a.set_ylabel('perda', fontsize=9, labelpad=1)
    a.text(0, 8.6, 'só o peso 2\n(vertical)', fontsize=9.4, ha='center', va='center', linespacing=1.3); a.text(-1.32, 3.1, 'só o peso 1\n(horizontal)', fontsize=9.4, ha='center', va='center', linespacing=1.3)
    ax.text(77.4+w/2, 7.4, 'afastar 1 no peso 1: perda 0,5\nafastar 1 no peso 2: perda 7,5', ha='center', va='center', fontsize=9.6, linespacing=1.45); assert f(1, 0) == .5 and f(0, 1) == 7.5
    salva(fig, 'vale_da_perda.png')

# ---- 2.7
def otimizadores():
    W, H = 11.6, 8.0; fig, ax = tela(W, H, 'O caminho de quatro otimizadores até o ponto de menor perda', '30 passos no mesmo vale da figura anterior; cada curva cinza junta pontos com a mesma perda')
    S = dict(SGD='vai e volta na direção íngreme', Adagrad='passos cada vez menores', RMSprop='passo parecido nas duas direções', Adam='ganha embalo, passa do ponto e volta')
    g1, g2 = np.meshgrid(np.linspace(-4.8, 2.2, 300), np.linspace(-2, 2, 200)); Z = (g1**2 + 15*g2**2)/2
    for i, (k, s) in enumerate(S.items()):
        px, py = 3+56*(i % 2), 36.5-34*(i//2); T = D['traj'][k]; w = np.array(T['w']); painel(ax, px, py, 54, 32, k, s); ax.text(px+52, py+29.6, f'taxa = {num(T["lr"], 2 if k == "SGD" else 1)}', fontsize=9.4, color=SEC, ha='right', va='center')
        a = grafico(fig, W, H, px+6, py+4.8, 46, 20.5, None); a.contour(g1, g2, Z, levels=[.3, 1.5, 4, 8, 14, 22], colors='#c9d1db', linewidths=.9)
        a.plot(*w.T, '-', color=AZUL, lw=1.6, zorder=3); a.plot(*w[1:].T, 'o', color=AZUL, ms=4, zorder=3); a.plot(*w[0], 'o', color=LARANJA, ms=10, mec='white', mew=1.5, zorder=5); a.plot(0, 0, '*', color=VERDE, ms=16, mec='white', mew=1, zorder=4.5)
        a.set(xlim=(-4.8, 2.2), ylim=(-2, 2), xticks=[-4, -2, 0, 2], yticks=[-1, 0, 1]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0)); a.yaxis.set_major_formatter(lambda v, _: num(v, 0)); a.set_ylabel('peso 2', fontsize=9, labelpad=0); a.set_xlabel('peso 1', fontsize=9, labelpad=0)
        if i == 0: a.text(-4.35, 1.72, 'início', fontsize=9.2, va='center', ha='center'); a.text(.25, -.72, 'menor perda', fontsize=9.2, va='center', bbox=dict(fc=PAINEL, ec='none', pad=.5, alpha=.85))
    salva(fig, 'otimizadores.png')

# ---- 2.10: derivada da ativação
def derivada():
    W, H = 11.6, 5.8; fig, ax = tela(W, H, 'Por que o erro é multiplicado pela derivada da ativação', 'os pesos mexem em z, e a sigmoid decide quanto desse movimento chega à previsão')
    painel(ax, 3, 2.5, 64, 45.5, 'O mesmo empurrão em z, dois resultados', 'aumentar z em 1 no meio da curva e na ponta dela'); painel(ax, 68.6, 2.5, 44.4, 45.5, 'A derivada mede essa sensibilidade', 'quanto ŷ muda quando z muda um pouquinho')
    x = np.linspace(-6, 6, 500); a = grafico(fig, W, H, 10.5, 9.5, 53, 30); a.plot(x, sig(x), color=AZUL, lw=2); a.set(xlim=(-6, 6), ylim=(0, 1.12), xlabel='soma ponderada z', yticks=[0, .5, 1]); a.set_ylabel('previsão ŷ', labelpad=1); virgula(a, 1, 'y'); a.xaxis.set_major_formatter(lambda v, _: num(v, 0))
    for z in (.358, 4):
        p, q = sig(z), sig(z+1); a.plot([z, z+1, z+1], [p, p, q], color=LARANJA, lw=2, zorder=4); ponto(a, z, p); ponto(a, z+1, q); print('z', z, p.round(3), q.round(3), 'dif', (q-p).round(3))
    a.text(1.65, .665, 'z sobe 1:\nŷ sobe 0,21', fontsize=9.6, va='center', linespacing=1.3); a.text(4.5, .845, 'z sobe 1:\nŷ sobe só 0,01', fontsize=9.6, va='center', ha='center', linespacing=1.3)
    b = grafico(fig, W, H, 76.5, 9.5, 33, 30); d = sig(x)*(1-sig(x)); b.plot(x, d, color=AZUL, lw=2); b.set(xlim=(-6, 6), ylim=(0, .29), xlabel='soma ponderada z', yticks=[0, .1, .2]); virgula(b, 1, 'y'); b.xaxis.set_major_formatter(lambda v, _: num(v, 0))
    for z, dx, dy, ha in ((.358, .5, .012, 'left'), (4, .5, .058, 'center')):
        v = sig(z)*(1-sig(z)); ponto(b, z, v, LARANJA); b.text(z+dx, v+dy, f'z = {num(z, 3 if z < 1 else 0)}: {num(v, 3)}', fontsize=9.6, ha=ha, va='center')
    salva(fig, 'derivada_ativacao.png')

# ---- 2.10: taxa de aprendizado
def taxa():
    W, H = 11.6, 5.4; fig, ax = tela(W, H, 'O efeito da taxa de aprendizado (η)', 'mesmo ponto de partida e mesma perda, (w − 2)²; mostrados os 6 primeiros passos'); w = 26.3; x = np.linspace(-6, 10, 300)
    for i, (e, t, s) in enumerate(((.02, '', 'pequena demais: quase não anda'), (.3, '', 'boa: chega logo ao fundo'), (.95, '', 'grande: pula de lado a lado'), (1.05, '', 'grande demais: sobe a cada pulo'))):
        px = 3+i*(w+1.6); painel(ax, px, 2.5, w, 41.5, f'η = {num(e)}', s); T = np.array(D['taxa'][str(e)][:7]); a = grafico(fig, W, H, px+4.5, 9, w-6.5, 25.5)
        a.plot(x, (x-2)**2, color=EIXO, lw=1.6); a.plot(T, (T-2)**2, '-', color=AZUL, lw=1.4, zorder=3); a.plot(T[1:], (T[1:]-2)**2, 'o', color=AZUL, ms=6, mec='white', mew=1, zorder=4); a.plot(T[0], 16, 'o', color=LARANJA, ms=10, mec='white', mew=1.5, zorder=5)
        a.set(xlim=(-6, 10), ylim=(-1, 62), xticks=[-4, 2, 8], yticks=[0, 20, 40, 60]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0)); a.set_xlabel('peso w', fontsize=9, labelpad=1)
        if i == 0: a.set_ylabel('perda', fontsize=9, labelpad=0); a.text(-1.4, 17.5, 'início', fontsize=9.2, va='center')
        print(e, 'perda depois de 6', round((T[-1]-2)**2, 3), 'w', T.round(2))
    salva(fig, 'taxa_aprendizado.png')

# ---- 2.10: Adam e RMSprop
def adam():
    W, H = 11.6, 7.6; fig, ax = tela(W, H, 'Como RMSprop e Adam ajustam o passo de cada peso', 'dois pesos recebem gradientes muito diferentes; altura = passo ÷ taxa de aprendizado, em 20 atualizações')
    C = [('sgd', 'SGD', 'passo = gradiente'), ('rms', 'RMSprop', 'divide pelo tamanho típico do gradiente'), ('adam', 'Adam', 'divide e também tira a média')]; w = 35.6
    N = [['4 para um lado, 3,6 para o outro', 'mesmo tamanho nos dois pesos', 'as idas e vindas se cancelam'], ['0,04: pequeno demais para aparecer', 'passo cheio, apesar do gradiente fraco', 'passo cheio, sempre no mesmo sentido']]
    for j, (k, t, s) in enumerate(C):
        px = 3+j*(w+1.6); painel(ax, px, 2.5, w, 63.5, t, s)
        for i in (0, 1):
            y0 = 35 if i == 0 else 7.5; a = grafico(fig, W, H, px+4.5, y0, w-7, 19); v = D['passos'][k][i]; a.bar(range(1, 21), v, .72, color=AZUL if i == 0 else LARANJA); a.axhline(0, color=EIXO, lw=.9)
            a.set(ylim=(-4.4, 4.4), xlim=(.2, 20.8), yticks=[-4, 0, 4], xticks=[1, 10, 20]); a.yaxis.set_major_formatter(lambda v, _: num(v, 0)); ax.text(px+w/2+1, y0+21.6, N[i][j], ha='center', fontsize=9.4, va='center')
            if j == 0: a.set_ylabel('peso A' if i == 0 else 'peso B', fontsize=10, color=TINTA, weight='bold', labelpad=0)
            a.set_xlabel('atualização', fontsize=8.8, labelpad=0)
    salva(fig, 'adam_rmsprop.png')

# ---- 2.11: L1 e L2
def regularizacao():
    W, H = 11.6, 7.4; fig, ax = tela(W, H, 'L1 e L2: duas formas de puxar os pesos para zero', 'um neurônio com 8 entradas, das quais só a 1, a 4 e a 6 influenciam a resposta (simulação)'); R = D['reg']; x = np.linspace(-2, 2, 200)
    for j, (k, t, c, s1, s2) in enumerate((('l1', 'L1', AZUL, 'puxa com a mesma força em qualquer tamanho', 'cada peso perde 0,3 de tamanho; os menores que isso zeram'), ('l2', 'L2', LARANJA, 'puxa forte o peso grande e fraco o pequeno', 'cada peso encolhe um terço: nenhum zera'))):
        px = 3+56*j; painel(ax, px, 2.5, 54, 61.5, t); ax.text(px+2, 57.6, s1, fontsize=10, color=SEC, va='center'); a = grafico(fig, W, H, px+7.5, 40, 43, 14.5); a.axhline(0, color=EIXO, lw=.9); a.axvline(0, color=EIXO, lw=.9)
        if k == 'l1': a.plot([-2, 0], [-1, -1], color=c, lw=2); a.plot([0, 2], [1, 1], color=c, lw=2)
        else: a.plot(x, 2*x, color=c, lw=2)
        a.set(xlim=(-2, 2), ylim=(-4.4, 4.4), yticks=[-4, 0, 4], xticks=[-2, -1, 0, 1, 2]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0)); a.yaxis.set_major_formatter(lambda v, _: num(v, 0)); a.set_xlabel('valor do peso', fontsize=9, labelpad=0); a.set_ylabel('força do puxão', fontsize=9, labelpad=0)
        ax.text(px+2, 33, s2, fontsize=10, color=SEC, va='center'); b = grafico(fig, W, H, px+7.5, 8, 43, 19.5); n = np.arange(1, 9); b.axhline(0, color=EIXO, lw=.9)
        b.bar(n-.2, R['sem'], .34, color='#c9d1db'); b.bar(n+.2, R[k], .34, color=c); b.set(ylim=(-1.6, 2.15), xlim=(.4, 8.6), xticks=n, yticks=[-1, 0, 1, 2]); b.yaxis.set_major_formatter(lambda v, _: num(v, 0)); b.set_xlabel('peso de cada entrada', fontsize=9, labelpad=1)
        for q, v in zip(n, R[k]):
            if k == 'l1' and abs(v) < 1e-9: b.text(q+.2, .1, '0', ha='center', fontsize=9.5, weight='bold')
        for xx, cc, tt in ((24, '#c9d1db', 'sem penalidade'), (39.5, c, 'com '+t)): ax.add_patch(Rectangle((px+xx, 28.7), 1.6, 1.6, fc=cc, ec='none', zorder=4)); ax.text(px+xx+2.4, 29.5, tt, fontsize=9.2, va='center')
    salva(fig, 'regularizacao_l1_l2.png')
if __name__ == '__main__':
    import sys
    for f in (ativacao, perdas, vale, otimizadores, derivada, taxa, adam, regularizacao):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
