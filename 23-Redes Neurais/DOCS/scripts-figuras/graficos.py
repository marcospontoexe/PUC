# Figuras das seções 2.5, 2.6, 2.7 (vale, primeiro passo, otimizadores, formatos, três pesos), 2.10 (derivada da ativação, taxa de aprendizado, Adam e RMSprop) e 2.11 (L1 e L2).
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
    f = lambda a, b: (a**2 + 15*b**2)/2; niveis = [1.5, 4, 8, 14, 22]; cz = '#aeb8c4'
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
    for n in niveis: a.text(1.35, np.sqrt(max(2*n-1.35**2, 0)/15), num(n, 1 if n == 1.5 else 0), fontsize=8.8, ha='center', va='center', weight='bold' if n == 8 else 'normal', bbox=dict(fc=PAINEL, ec='none', pad=1), zorder=4)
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

# ---- 2.7: o primeiro passo do SGD, um peso de cada vez
def primeiro_passo():
    W, H = 11.6, 6.2; fig, ax = tela(W, H, 'O primeiro passo do SGD, um peso de cada vez', 'a mesma taxa (0,12) e o mesmo tipo de conta; o que muda é a inclinação da curva')
    casos = ((3, 'Peso 1: curva suave', 'gradiente = peso 1', 1, -4.0, 'faltavam 4 para o fundo e o passo foi de 0,48:\nquase não saiu do lugar'),
             (59, 'Peso 2: curva íngreme', 'gradiente = 15 × peso 2', 15, 1.5, 'faltava 1,5 para o fundo e o passo foi de 2,7:\npassou direto e parou do outro lado'))
    for px, tit, sub, k, w0, fim in casos:
        painel(ax, px, 2.5, 54, 49.5, tit, sub); a = grafico(fig, W, H, px+6, 14.5, 46, 29); f = lambda p: k*p*p/2; p = np.linspace(-4.7, 4.7, 600)
        a.plot(p, f(p), color=EIXO, lw=2.2, zorder=2); g = k*w0; w1 = w0-.12*g; print(tit, 'gradiente', g, 'passo', round(.12*g, 3), 'novo', round(w1, 3), 'perda', f(w0), '->', round(f(w1), 3))
        d = .75 if k == 1 else .2; a.plot([w0-d, w0+d], [f(w0)-g*d, f(w0)+g*d], color=LARANJA, lw=3, zorder=3)                     # reta que mostra a inclinação no início
        a.annotate('', (w1, f(w0)), (w0, f(w0)), arrowprops=dict(arrowstyle='-|>', color=AZUL, lw=2.2, shrinkA=6, shrinkB=0), zorder=4); a.plot([w1, w1], [f(w0), f(w1)], color=AZUL, lw=1.2, ls=(0, (3, 3)), zorder=3)
        a.plot(w0, f(w0), 'o', color=LARANJA, ms=11, mec='white', mew=1.5, zorder=6); a.plot(w1, f(w1), 'o', color=AZUL, ms=9, mec='white', mew=1.5, zorder=6); a.plot(0, 0, '*', color=VERDE, ms=17, mec='white', mew=1, zorder=5, clip_on=False)
        if k == 1:
            a.text(-3.0, 11.6, 'início em −4\ninclinação: −4', fontsize=9.6, ha='center', va='center', linespacing=1.35)
            a.text(-3.2, 8.1, 'anda 0,48', fontsize=9.6, color=TINTA, va='center'); a.text(-3.2, 6.3, 'para em −3,52', fontsize=9.6, va='center')
        else:
            a.text(1.95, 15.6, 'início em 1,5\ninclinação: 22,5', fontsize=9.6, va='center', linespacing=1.35); a.text(.15, 18.1, 'anda 2,7', fontsize=9.6, ha='center', va='center'); a.text(-1.5, 10.8, 'para em −1,2', fontsize=9.6, ha='right', va='center')
        a.set(xlim=(-4.7, 4.7), ylim=(0, 20), xticks=[-4, -2, 0, 2, 4], yticks=[0, 5, 10, 15, 20]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0)); a.set_xlabel('valor do peso', fontsize=9, labelpad=1); a.set_ylabel('perda que vem deste peso', fontsize=9, labelpad=1)
        ax.text(px+27, 6.6, fim, ha='center', va='center', fontsize=10, linespacing=1.45)
    salva(fig, 'primeiro_passo_sgd.png')

# ---- 2.7: terrenos de duas redes de verdade, com 5 pontos de treino
def eixos3d(a, fmt=0):
    for e in (a.xaxis, a.yaxis, a.zaxis): e.set_pane_color((1, 1, 1, 0)); e._axinfo['grid'].update(color=GRADE, linewidth=.7); e.line.set_color(EIXO); e.set_major_formatter(lambda v, _: num(v, fmt))
    a.tick_params(labelsize=8.4, pad=-2)
def formatos():
    from matplotlib.colors import LinearSegmentedColormap
    cm = LinearSegmentedColormap.from_list('azul', ['#e3effc', '#7fb3ee']); cz = '#8793a1'
    W, H = 11.6, 6.4; fig, ax = tela(W, H, 'Nem todo terreno é uma tigela com fundo em (0; 0)', 'a perda (MSE) de duas redes pequenas, calculada com 5 pontos de treino; a estrela marca o fundo')
    x = np.array([-2., -1, 0, 1, 2]); mse = lambda h, y, a, b: np.mean([(h(a, b, xi)-yi)**2 for xi, yi in zip(x, y)], axis=0)
    A = lambda a, b: mse(lambda a, b, xi: a*xi+b, 2*x+1, a, b); B = lambda a, b: mse(lambda a, b, xi: b*np.tanh(a*xi), 2*np.tanh(x), a, b)
    print('fundos', A(2, 1), B(1, 2), B(-1, -2), 'na origem', A(0, 0), round(float(B(0, 0)), 3))
    def altura(f, u, teto, lim):                              # para cada valor do 1º número, até onde o 2º pode ir sem passar do teto (a perda é uma parábola nele)
        c0, c1, c2 = f(u, 0), f(u, 1), f(u, -1); q = (c1+c2)/2-c0; r = (c1-c2)/2; q = np.maximum(q, 1e-9); d = np.sqrt(np.maximum(r*r-4*q*(c0-teto), 0)); return np.clip((-r-d)/(2*q), *lim), np.clip((-r+d)/(2*q), *lim)
    for px, t, s, f, lx, ly, teto, est, nv, nomes, vista in ((3, 'Um neurônio, sem camada oculta', 'previsão = w × x + b', A, (-1.2, 5.2), (-3.5, 5.5), 16, [(2, 1)], [1, 4, 9, 16], ('w', 'b'), (30, -58)),
            (59, 'Uma rede com camada oculta', 'previsão = w2 × tanh(w1 × x)', B, (-3, 3), (-4, 4), 6, [(1, 2), (-1, -2)], [.3, 1, 2, 4, 8, 16], ('w1', 'w2'), (48, -28))):
        painel(ax, px, 2.5, 54, 51.5, t, s); u, v = np.meshgrid(np.linspace(*lx, 301), np.linspace(*ly, 301)); Z = f(u, v)
        a = fig.add_axes([(px-1.6)/116, 13/64, 28/116, 32/64], projection='3d', facecolor='none', computed_zorder=False); a.set_zorder(3)
        borda = np.linspace(*((2-8**.5+.001, 2+8**.5-.001) if px == 3 else lx), 161); lo, hi = altura(f, borda, teto, ly); k = np.linspace(0, 1, 121)[:, None]; U = np.tile(borda, (121, 1)); V = lo+k*(hi-lo); ZZ = f(U, V)
        a.plot_surface(U, V, ZZ, cmap=cm, vmin=0, vmax=teto, rcount=121, ccount=161, lw=0, antialiased=False, alpha=.9, zorder=1); a.contour(u, v, np.where(Z > teto*1.02, np.nan, Z), levels=[n for n in nv if n <= teto], colors=cz, linewidths=.9, zorder=3)
        for q in est: a.plot([q[0]], [q[1]], [0], '*', color=VERDE, ms=14, mec='white', mew=1, zorder=6)
        if px == 59: a.plot([0], [0], [B(0, 0)], 'X', color=TINTA, ms=8, mec='white', mew=1.1, zorder=6)
        a.set(xlim=lx, ylim=ly, zlim=(0, teto), zticks=[0, teto/2, teto]); a.set_xticks([0, 2, 4] if px == 3 else [-2, 0, 2]); a.set_yticks([-2, 1, 4] if px == 3 else [-3, 0, 3]); a.view_init(*vista); a.set_box_aspect((1.1, 1.1, .8), zoom=.84); eixos3d(a)
        a.set_xlabel(nomes[0], fontsize=9, labelpad=-4); a.set_ylabel(nomes[1], fontsize=9, labelpad=-4)
        a = grafico(fig, W, H, px+31.8, 15.5, 20.4, 28.5, None); cs = a.contour(u, v, Z, levels=nv, colors='#aeb8c4', linewidths=1)
        a.set(xlim=lx, ylim=ly, xticks=[0, 2, 4] if px == 3 else [-2, 0, 2], yticks=[-2, 0, 1, 4] if px == 3 else [-2, 0, 2]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0)); a.yaxis.set_major_formatter(lambda v, _: num(v, 0)); a.set_xlabel(nomes[0], fontsize=9, labelpad=0); a.set_ylabel(nomes[1], fontsize=9, labelpad=-1)
        # a perda de cada curva, escrita sobre ela, nos dois lados do vale
        colunas = [(2, -9, 1)] if px == 3 else [(2.5, -9, 9), (-2.5, -9, 9)]
        for X, y0, y1 in colunas:
            for n in nv:
                for Y in (q[0] for q in altura(f, np.array([X]), n, (-9, 9))):
                    if y0 < Y < y1 and ly[0]+.2 < Y < ly[1]-.2: a.text(X, Y, num(n, 1 if n < 1 else 0), fontsize=8.6, color=SEC, ha='center', va='center', bbox=dict(fc=PAINEL, ec='none', pad=.7), zorder=4)
        if px == 59:
            for q in ((-.7, 1.4), (-1.4, .7)):                # o mesmo SGD, saindo de dois lugares próximos
                T = [np.array(q)]; h = 1e-5
                for _ in range(400): c = T[-1]; g = np.array([(B(c[0]+h, c[1])-B(c[0]-h, c[1]))/(2*h), (B(c[0], c[1]+h)-B(c[0], c[1]-h))/(2*h)]); T.append(c-.05*g)
                T = np.array(T); print('SGD de', q, 'chega em', T[-1].round(3), 'perda', round(float(B(*T[-1])), 5)); a.plot(*T.T, color=AZUL, lw=2, zorder=4.2); a.plot(*T[0], 'o', color=LARANJA, ms=9, mec='white', mew=1.4, zorder=5)
            a.plot(0, 0, 'X', color=TINTA, ms=9, mec='white', mew=1.2, zorder=5); a.text(.3, -.02, 'sela', fontsize=9.2, va='center', zorder=6, bbox=dict(fc=PAINEL, ec='none', pad=.5))
        for q in est: a.plot(*q, '*', color=VERDE, ms=16, mec='white', mew=1, zorder=4.5)
        ax.text(px+27, 7.6, 'uma tigela, mas com o fundo em w = 2 e b = 1,\nos valores que acertam os 5 pontos' if px == 3 else 'dois fundos iguais, em (1; 2) e (−1; −2): o SGD chega\na um ou ao outro, conforme o início (pontos laranja)', ha='center', va='center', fontsize=9.6, linespacing=1.45)
    salva(fig, 'formatos_da_perda.png')

# ---- 2.7: a perda com três pesos: cascas e fatias
def tres_pesos():
    W, H = 11.6, 6.9; fig, ax = tela(W, H, 'A perda com três pesos', 'perda = (peso 1² + 15 × peso 2² + 5 × peso 3²) ÷ 2; não sobra um eixo para desenhar a altura')
    painel(ax, 3, 2.5, 47, 56.5, '1. As curvas viram cascas', 'uma dentro da outra, cortadas ao meio para mostrar o interior'); painel(ax, 51.6, 2.5, 61.4, 56.5, '2. Ou olha-se uma fatia de cada vez', 'com o peso 3 parado num valor, volta o mapa de dois pesos')
    a = fig.add_axes([1.5/116, 11/69, 49/116, 42/69], projection='3d', facecolor='none', computed_zorder=False); a.set_zorder(3); u, v = np.meshgrid(np.linspace(0, np.pi, 90), np.linspace(0, np.pi, 90)); c = np.linspace(0, 2*np.pi, 200)
    from matplotlib.colors import to_rgb
    for n, cor in ((22, '#cfe2f9'), (8, '#9cc5f3'), (1.5, '#5f9fe8')):                     # de fora para dentro; só a metade de trás (peso 2 >= 0)
        r = np.sqrt(2*n/np.array([1, 15, 5])); luz = (.86+.14*np.clip(.55-.75*np.sin(u)*np.cos(v)+.35*np.cos(u), 0, 1))[..., None]
        a.plot_surface(r[0]*np.cos(u), r[1]*np.sin(u)*np.sin(v), r[2]*np.sin(u)*np.cos(v), facecolors=np.clip(np.array(to_rgb(cor))*luz, 0, 1), lw=0, antialiased=False, shade=False, rcount=90, ccount=90, zorder=1)
        a.plot(r[0]*np.cos(c), 0*c, r[2]*np.sin(c), color=TINTA if n == 8 else '#6d7a88', lw=2 if n == 8 else 1.3, zorder=3); a.text(0, 0, r[2]+.24, num(n, 1 if n == 1.5 else 0), fontsize=9.6, weight='bold' if n == 8 else 'normal', ha='center', va='center', zorder=6)
    a.plot([0], [0], [0], '*', color=VERDE, ms=16, mec='white', mew=1, zorder=7); a.set(xlim=(-6.7, 6.7), ylim=(-1.8, 1.8), zlim=(-3, 3), xticks=[-4, 0, 4], yticks=[-1, 0, 1], zticks=[-2, 0, 2]); a.view_init(24, -56); a.set_box_aspect((1.5, 1.25, 1.1), zoom=.9); eixos3d(a)
    a.set_xlabel('peso 1', fontsize=9, labelpad=-4); a.set_ylabel('peso 2', fontsize=9, labelpad=-4); a.set_zlabel('peso 3', fontsize=9, labelpad=-6); ax.text(26.5, 6.8, 'todos os pontos de uma casca têm a mesma perda,\nque é o número escrito nela', ha='center', va='center', fontsize=9.6, linespacing=1.45)
    g1, g2 = np.meshgrid(np.linspace(-6.9, 6.9, 500), np.linspace(-1.85, 1.85, 200))
    for i, p3 in enumerate((0, 1, 2)):
        y0 = 38.2-i*13.2; a = grafico(fig, W, H, 69, y0, 42, 11.2, None); Z = (g1**2+15*g2**2+5*p3**2)/2; nv = [n for n in (1.5, 4, 8, 14, 22) if n > 2.5*p3**2+.01]
        for n in nv: a.contour(g1, g2, Z, levels=[n], colors=TINTA if n == 8 else '#aeb8c4', linewidths=1.8 if n == 8 else 1); a.text(np.sqrt(2*n-5*p3**2), 0, num(n, 1 if n == 1.5 else 0), fontsize=8.6, ha='center', va='center', weight='bold' if n == 8 else 'normal', bbox=dict(fc=PAINEL, ec='none', pad=.8), zorder=4)
        a.plot(0, 0, '*' if p3 == 0 else 'o', color=VERDE if p3 == 0 else SEC, ms=15 if p3 == 0 else 6, mec='white', mew=1, zorder=5); a.set(xlim=(-6.9, 6.9), ylim=(-1.85, 1.85), xticks=[-4, 0, 4] if i == 2 else [], yticks=[-1, 0, 1]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0)); a.yaxis.set_major_formatter(lambda v, _: num(v, 0)); a.set_ylabel('peso 2', fontsize=8.6, labelpad=0)
        if i == 2: a.set_xlabel('peso 1', fontsize=9, labelpad=0)
        ax.text(53.6, y0+7.2, f'peso 3 = {p3}', va='center', fontsize=10.4, weight='bold'); ax.text(53.6, y0+4, f'menor perda: {num(2.5*p3**2, 0 if p3 != 1 else 1)}', va='center', fontsize=9.4)
    ax.text(82.3, 5, 'o fundo de verdade só aparece na fatia do peso 3 = 0', ha='center', va='center', fontsize=9.6); salva(fig, 'perda_tres_pesos.png')

# ---- 2.7
def otimizadores():
    W, H = 11.6, 8.0; fig, ax = tela(W, H, 'O caminho de quatro otimizadores até o ponto de menor perda', '30 passos no mesmo vale; o número em cada curva cinza é a perda')
    S = dict(SGD='vai e volta na direção íngreme', Adagrad='passos cada vez menores', RMSprop='passo parecido nas duas direções', Adam='ganha embalo, passa do ponto e volta')
    g1, g2 = np.meshgrid(np.linspace(-4.8, 2.2, 300), np.linspace(-2, 2, 200)); Z = (g1**2 + 15*g2**2)/2
    for i, (k, s) in enumerate(S.items()):
        px, py = 3+56*(i % 2), 36.5-34*(i//2); T = D['traj'][k]; w = np.array(T['w']); painel(ax, px, py, 54, 32, k, s); ax.text(px+52, py+29.6, f'taxa = {num(T["lr"], 2 if k == "SGD" else 1)}', fontsize=9.4, color=SEC, ha='right', va='center')
        a = grafico(fig, W, H, px+6, py+4.8, 46, 20.5, None); a.contour(g1, g2, Z, levels=[1.5, 4, 8, 14, 22], colors='#c9d1db', linewidths=.9)
        for n in (1.5, 4, 8, 14, 22): a.text(1.35, -np.sqrt((2*n-1.35**2)/15), num(n, 1 if n == 1.5 else 0), fontsize=8.4, color=SEC, ha='center', va='center', bbox=dict(fc=PAINEL, ec='none', pad=.6), zorder=2)
        a.plot(*w.T, '-', color=AZUL, lw=1.6, zorder=3); a.plot(*w[1:].T, 'o', color=AZUL, ms=4, zorder=3); a.plot(*w[0], 'o', color=LARANJA, ms=10, mec='white', mew=1.5, zorder=5); a.plot(0, 0, '*', color=VERDE, ms=16, mec='white', mew=1, zorder=4.5)
        a.set(xlim=(-4.8, 2.2), ylim=(-2, 2), xticks=[-4, -2, 0, 2], yticks=[-1, 0, 1]); a.xaxis.set_major_formatter(lambda v, _: num(v, 0)); a.yaxis.set_major_formatter(lambda v, _: num(v, 0)); a.set_ylabel('peso 2', fontsize=9, labelpad=0); a.set_xlabel('peso 1', fontsize=9, labelpad=0)
        if i == 0: a.text(-4.35, 1.72, 'início', fontsize=9.2, va='center', ha='center'); a.text(.28, .17, 'menor perda', fontsize=9.2, va='center', bbox=dict(fc=PAINEL, ec='none', pad=.5, alpha=.85))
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
    for f in (ativacao, perdas, vale, primeiro_passo, otimizadores, formatos, tres_pesos, derivada, taxa, adam, regularizacao):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
