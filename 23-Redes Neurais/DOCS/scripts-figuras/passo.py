# Figuras da seção 2.10 (neurônio, cadeia do gradiente, perda, gradiente por peso, ciclo) e da 2.11 (validações).
from estilo import *
import numpy as np
D = dados(); F = D['fruta']; A1, A2 = F['amostras']

# ---- 2.10: um neurônio por dentro
def neuronio():
    fig, ax = tela(11.6, 6.6, 'Um neurônio por dentro: somar e ativar', 'os dois neurônios ocultos da rede da fruta recebem as mesmas entradas e têm pesos próprios')
    L = [(29, 'h1', ('0,5', '−0,2', '0,1'), ('0,8 × 0,5 = 0,40', '0,3 × (−0,2) = −0,06', 'viés: 0,10'), 'z = 0,44', 'a = 0,44', 'positivo: passa direto', AZUL, AZUL_C),
         (2.5, 'h2', ('−0,3', '0,6', '−0,1'), ('0,8 × (−0,3) = −0,24', '0,3 × 0,6 = 0,18', 'viés: −0,10'), 'z = −0,16', 'a = 0', 'negativo: a ReLU zera', SEC, 'white')]
    for y, n, p, c, z, a, s, cor, f in L:
        painel(ax, 3, y, 110, 25.5 if y > 5 else 25); ax.text(5.5, y+22.5, f'Neurônio {n}', fontsize=12, weight='bold', va='center'); m = y+10.5
        for dy, e, w in ((6.5, 'x1 = 0,8', p[0]), (0, 'x2 = 0,3', p[1]), (-6.5, 'viés', p[2])):
            caixa(ax, 13, m+dy, 13, 4, e, SEC, 'white', fs=9.6); seta(ax, (19.8, m+dy), (42.6, m+dy*.42), cor=AZUL)
            ax.text(29.5, m+dy*.76+1.5, f'peso {w}' if e != 'viés' else w, fontsize=9.4, ha='center', va='center', bbox=dict(fc=PAINEL, ec='none', pad=.6), zorder=3)
        caixa(ax, 54, m, 22, 14.5, '', AZUL, AZUL_C); ax.text(54, m+4.9, '1. Soma ponderada', ha='center', va='center', fontsize=9.8, weight='bold', zorder=5)
        for i, t in enumerate(c): ax.text(54, m+2-i*2.2, t, ha='center', va='center', fontsize=9, zorder=5)
        ax.text(54, m-5, z, ha='center', va='center', fontsize=10.2, weight='bold', zorder=5); seta(ax, (65.3, m), (71, m), AZUL, 2)
        caixa(ax, 80.5, m, 18, 14.5, '', cor, f); ax.text(80.5, m+4.9, '2. Ativação (ReLU)', ha='center', va='center', fontsize=9.8, weight='bold', zorder=5)
        ax.plot([74.5, 80.5, 85.5], [m-1.2, m-1.2, m+3], color=cor, lw=2, zorder=5); q = 82.6 if n == 'h1' else 77.8; ax.plot(q, m+.57 if n == 'h1' else m-1.2, 'o', color=LARANJA, ms=8, mec='white', mew=1.3, zorder=6)
        ax.text(80.5, m-5, a, ha='center', va='center', fontsize=10.2, weight='bold', zorder=5); seta(ax, (89.8, m), (96, m), cor, 2)
        ax.text(97, m+1.2, 'vai para a saída', fontsize=9.6, va='center'); ax.text(97, m-1.4, s, fontsize=8.8, color=SEC, va='center')
    salva(fig, 'neuronio.png')

# ---- 2.10 c: a cadeia
def cadeia():
    fig, ax = tela(11.6, 7.2, 'O gradiente de um peso do início, elo por elo', 'o peso w liga x1 ao neurônio h1; a previsão foi 0,589 e o certo era 1')
    painel(ax, 3, 30.5, 110, 31.5, 'A cadeia inteira: quatro valores mudam antes da perda'); painel(ax, 3, 2.5, 53.5, 26, 'O produto dos elos'); painel(ax, 58.5, 2.5, 54.5, 26, 'Um peso da última camada: cadeia curta')
    N = [('peso w', '0,5'), ('soma z1', '0,44'), ('ativação a1', '0,44'), ('soma z', '0,358'), ('previsão ŷ', '0,589'), ('perda', '0,530')]; X = np.linspace(13, 103, 6); y = 46.5
    E = [('× 0,8', 'entrada x1'), ('× 1', 'ReLU ligada'), ('× 0,7', 'peso seguinte'), ('× 0,242', 'derivada da\nsigmoid'), ('× (−1,699)', 'derivada\nda perda')]
    for i, (n, v) in enumerate(N):
        ult = i in (0, 5); caixa(ax, X[i], y, 12.4, 7.4, f'{n}\n{v}', LARANJA if ult else AZUL, LARANJA_C if ult else AZUL_C, fs=9.6, linespacing=1.4)
        if i < 5:
            m = (X[i]+X[i+1])/2; seta(ax, (X[i]+6.4, y+1.6), (X[i+1]-6.4, y+1.6), AZUL, 1.8, ms=10); seta(ax, (X[i+1]-6.4, y-1.6), (X[i]+6.4, y-1.6), LARANJA, 1.8, ms=10)
            ax.text(m, y-6.6, E[i][0], ha='center', va='center', fontsize=10.2, weight='bold'); ax.text(m, y-9 if '\n' not in E[i][1] else y-9.9, E[i][1], ha='center', va='center', fontsize=8.8, color=SEC, linespacing=1.25)
    ax.text(6, 54.3, 'ida: mexer em w muda z1, que muda a1, que muda z, que muda ŷ, que muda a perda', fontsize=9.8, va='center'); ax.text(6, 33, 'volta: a backpropagation multiplica os elos da direita para a esquerda', fontsize=9.8, va='center')
    ax.text(29.7, 20.3, '−1,699 × 0,242 × 0,7 × 1 × 0,8 = −0,230', ha='center', va='center', fontsize=11, weight='bold')
    ax.text(29.7, 14.6, 'negativo: se w aumentar, a perda cai', ha='center', va='center', fontsize=9.8)
    ax.text(29.7, 8, 'conferindo: com w = 0,51, a perda vai\nde 0,5301 para 0,5278, ou seja, −0,0023', ha='center', va='center', fontsize=9.6, color=SEC, linespacing=1.45)
    for i, (x, (n, v)) in enumerate(zip((66.5, 79.3, 92.1, 104.9), [('peso', '0,7'), N[3], N[4], N[5]])):
        ult = i in (0, 3); caixa(ax, x, 18.5, 10.2, 6.6, f'{n}\n{v}', LARANJA if ult else AZUL, LARANJA_C if ult else AZUL_C, fs=9, linespacing=1.35)
        if i < 3: seta(ax, (x+7.6, 18.5), (x+5.2, 18.5), LARANJA, 1.8, ms=9)
    ax.text(85.7, 11, '−1,699 × 0,242 × 0,44 = −0,181', ha='center', va='center', fontsize=11, weight='bold'); ax.text(85.7, 6.6, 'os elos do fim são os mesmos do outro peso: calculam-se uma vez só', ha='center', va='center', fontsize=9.4, color=SEC)
    salva(fig, 'cadeia_gradiente.png')

# ---- 2.10 item 4: a perda da amostra
def perda():
    W, H = 11.6, 5.8; fig, ax = tela(W, H, 'A perda de uma amostra', 'a resposta certa é y = 1 (maçã), e a rede respondeu ŷ = 0,589')
    painel(ax, 3, 2.5, 60, 45.5, 'Quanto custa cada resposta, se o certo é 1', 'a curva é −ln(ŷ)'); painel(ax, 65, 2.5, 48, 45.5, 'A fórmula, termo a termo', 'só fica o termo da resposta certa')
    p = np.linspace(.03, 1, 400); a = grafico(fig, W, H, 9.5, 9.5, 50, 29.5); a.plot(p, -np.log(p), color=AZUL, lw=2); a.set(xlim=(0, 1.02), ylim=(0, 3.4), xticks=[0, .25, .5, .75, 1], yticks=[0, 1, 2, 3], xlabel='previsão ŷ (chance de ser maçã)', ylabel='perda')
    a.xaxis.set_major_formatter(lambda v, _: num(v, 2)); a.yaxis.set_major_formatter(lambda v, _: num(v, 0))
    for q, t, dx, dy in ((.1, 'ŷ = 0,1: perda 2,303\n(errou com convicção)', .035, .12), (.9, 'ŷ = 0,9:\nperda 0,105', 0, .62)):
        a.plot(q, -np.log(q), 'o', color=AZUL, ms=8, mec='white', mew=1.5, zorder=5); a.text(q+dx, -np.log(q)+dy, t, fontsize=9.6, va='center', ha='left' if q < .5 else 'center', linespacing=1.35)
    q = A1['yh']; a.plot([q, q], [0, A1['L']], color=LARANJA, lw=1.4, ls=(0, (6, 4))); a.plot([0, q], [A1['L']]*2, color=LARANJA, lw=1.4, ls=(0, (6, 4))); a.plot(q, A1['L'], 'o', color=LARANJA, ms=11, mec='white', mew=1.5, zorder=6)
    a.text(q+.0, 1.02, 'a nossa: ŷ = 0,589,\nperda 0,530', fontsize=9.8, weight='bold', va='center', ha='center', linespacing=1.35)
    ax.text(89, 38, 'L = −[ y·ln(ŷ) + (1 − y)·ln(1 − ŷ) ]', ha='center', va='center', fontsize=11.5, weight='bold')
    caixa(ax, 77.5, 27, 20.5, 11, 'se é maçã (y = 1)\n1 × ln(0,5886)\n= −0,530', AZUL, AZUL_C, fs=9.8, linespacing=1.5); caixa(ax, 100.5, 27, 20.5, 11, 'se não é (y = 0)\n0 × ln(0,4114)\n= 0', EIXO, 'white', fs=9.8, linespacing=1.5); ax.text(89, 27, '+', ha='center', va='center', fontsize=14, weight='bold')
    seta(ax, (89, 20.5), (89, 16.3), SEC); caixa(ax, 89, 12.5, 32, 6.4, 'L = −[ −0,530 + 0 ] = 0,530', LARANJA, LARANJA_C, fs=11, weight='bold'); ax.text(89, 6, 'o sinal de menos deixa a perda positiva', ha='center', va='center', fontsize=9.4, color=SEC)
    salva(fig, 'perda_amostra.png')

# ---- 2.10 item 5: um gradiente por peso
def por_peso():
    fig, ax = tela(11.6, 8.4, 'Um gradiente por peso: do lote à atualização', 'lote de 2 frutas na rede de 9 parâmetros (6 pesos e 3 vieses), com taxa de aprendizado 0,1')
    painel(ax, 3, 2.5, 110, 71.5); n = ['w: x1 → h1', 'w: x2 → h1', 'viés de h1', 'w: x1 → h2', 'w: x2 → h2', 'viés de h2', 'w: h1 → saída', 'w: h2 → saída', 'viés da saída']
    C = [34, 49.5, 68, 85, 102]; G = [A1['g'], A2['g'], F['media'], F['antes'], F['depois']]; top = 53.2; dy = 5.1
    for x, w, t in ((41.7, 31, '1. cada amostra dá a sua\nopinião sobre cada peso'), (68, 14.5, '2. média\ndo lote'), (93.5, 31, '3. uma única atualização:\nnovo = antigo − 0,1 × média')): caixa(ax, x, 67.8, w, 7.6, t, SEC, 'white', fs=9.8, linespacing=1.4)
    for x, t in zip(C, ('fruta 1\n(é maçã)', 'fruta 2\n(não é)', 'gradiente\ndo peso', 'antes', 'depois')): ax.text(x, 60, t, ha='center', va='center', fontsize=9.8, weight='bold', linespacing=1.3)
    for i in range(9):
        y = top-i*dy; ax.text(6.5, y, n[i], fontsize=10, va='center')
        if i in (3, 6): ax.plot([5, 111], [y+dy/2]*2, color=BORDA, lw=1, zorder=1)
        for j, x in enumerate(C):
            v = G[j][i]
            if j < 3:
                k = min(abs(v)/.6, 1); f = CINZA_C if abs(v) < 5e-4 else matplotlib.colors.to_hex((1-k*.55)*np.ones(3)+k*.55*np.array(matplotlib.colors.to_rgb(LARANJA if v > 0 else AZUL)))
                ax.add_patch(FancyBboxPatch((x-6, y-1.9), 12, 3.8, boxstyle='round,pad=0,rounding_size=.5', fc=f, ec='none', zorder=2))
            ax.text(x, y, num(v, 3), ha='center', va='center', fontsize=10, zorder=3, weight='bold' if j in (2, 4) else 'normal')
        seta(ax, (91, y), (96, y), EIXO, 1.3, ms=9)
    for x, c, t in ((8, AZUL, 'negativo: o peso sobe'), (32, LARANJA, 'positivo: o peso desce'), (57, CINZA_C, 'zero: esta fruta não opina (h2 estava desligado)')): ax.add_patch(Rectangle((x-1.4, 7.0), 2, 2, fc=c, ec='none', alpha=.55 if c != CINZA_C else 1, zorder=3)); ax.text(x+1.6, 8.0, t, fontsize=9.4, va='center')
    ax.text(111, 4.7, f'perda média do lote: {num(F["perda_antes"], 3)} antes, {num(F["perda_depois"], 3)} depois', ha='right', va='center', fontsize=9.8, weight='bold'); salva(fig, 'gradiente_por_peso.png')

# ---- 2.10: o ciclo completo
def ciclo_completo():
    fig, ax = tela(11.6, 7.0, 'O ciclo completo: um laço dentro do outro', 'no exemplo de 14 elementos, o laço de dentro roda 7 vezes por época, e o de fora, 7 vezes')
    ax.add_patch(FancyBboxPatch((3, 2.5), 110, 57.5, boxstyle='round,pad=0,rounding_size=1.4', fc=PAINEL, ec=SEC, lw=1.6, zorder=.5)); ax.text(6, 56.6, 'PARA CADA ÉPOCA', fontsize=12.5, weight='bold', va='center'); ax.text(110, 56.6, 'repete 7 vezes', fontsize=10.5, color=SEC, va='center', ha='right')
    caixa(ax, 58, 50, 78, 5.6, 'embaralha os dados de treino (recomendado quando não é uma série temporal)', SEC, 'white', fs=10); seta(ax, (58, 47), (58, 43.2))
    ax.add_patch(FancyBboxPatch((8, 15), 100, 28, boxstyle='round,pad=0,rounding_size=1.4', fc='white', ec=AZUL, lw=1.6, zorder=1)); ax.text(11, 39.6, 'PARA CADA LOTE', fontsize=12.5, weight='bold', va='center'); ax.text(105, 39.6, 'repete 7 vezes por época', fontsize=10.5, color=SEC, va='center', ha='right')
    P = [('1. Forward pass', 'as 2 amostras\nviram 2 previsões', AZUL, AZUL_C), ('2. Perda', 'compara com o certo\ne tira a média', AZUL, AZUL_C), ('3. Backpropagation', 'calcula o gradiente\nde cada peso', LARANJA, LARANJA_C), ('4. Otimizador', 'atualiza cada peso\numa vez', VERDE, VERDE_C)]; X = [21.5, 46, 70.5, 95]
    for i, (x, (t, s, c, f)) in enumerate(zip(X, P)):
        caixa(ax, x, 30, 20.5, 11.5, '', c, f); ax.text(x, 33.2, t, ha='center', va='center', fontsize=10.4, weight='bold', zorder=5); ax.text(x, 28.2, s, ha='center', va='center', fontsize=9.4, zorder=5, linespacing=1.35)
        if i < 3: seta(ax, (x+10.4, 30), (X[i+1]-10.5, 30), SEC, 1.8)
    ax.plot([95, 95, 21.5], [24.1, 19.5, 19.5], color=SEC, lw=1.6, zorder=2); seta(ax, (21.5, 19.5), (21.5, 24), SEC); ax.text(58, 17.4, 'próximo lote, já com os pesos novos', ha='center', va='center', fontsize=9.8)
    seta(ax, (58, 14.8), (58, 11.3)); caixa(ax, 58, 8, 78, 6, 'fim da época: mede a perda na validação, se houver, sem mexer nos pesos', SEC, 'white', fs=10); salva(fig, 'ciclo_completo.png')

# ---- 2.11: validação cruzada
def cruzada():
    ac = D['kfold']; n = [114]*4 + [113]                                    # exames na parte de teste de cada rodada
    erros = [round((1-a)*k) for a, k in zip(ac, n)]; m = 100*np.mean(ac)
    assert all(abs(1-e/k-a) < 1e-9 for e, k, a in zip(erros, n, ac)); print('kfold', np.round(ac, 4), 'erros', erros, 'media', m)
    fig, ax = tela(11.6, 10.6, 'Validação cruzada, passo a passo', 'base de câncer de mama do scikit-learn: 569 exames divididos em 5 partes')
    # A: os quatro passos de uma rodada, com os mesmos números da lista do texto
    painel(ax, 3, 66, 110, 29.5, 'A. Uma rodada por dentro', 'exemplo: a rodada 1, em que a parte 1 fica para o teste')
    P = [(17, 'Cria o modelo', 'com pesos sorteados', SEC, 'white', ()), (44.7, 'Treina', 'os pesos mudam a cada lote', AZUL, AZUL_C, (2, 3, 4, 5)),
         (72.3, 'Testa', 'os pesos não mudam mais', LARANJA, LARANJA_C, (1,)), (99.5, 'Guarda a nota', 'e descarta o modelo', VERDE, VERDE_C, ())]
    for i, (x, t, s, c, fundo, partes) in enumerate(P):
        caixa(ax, x, 77.3, 23, 17.4, '', c, fundo); no(ax, x-8.6, 83, 1.7, str(i+1), c, c if c != SEC else SEC, fs=10, color='white', weight='bold')
        ax.text(x-5.6, 83, t, fontsize=11, weight='bold', va='center', zorder=5); ax.text(x, 78.6, s, fontsize=9.4, ha='center', va='center', zorder=5)
        if partes: ax.text(x, 75.6, 'com as partes' if len(partes) > 1 else 'com a parte', fontsize=8.8, color=SEC, ha='center', va='center', zorder=5)
        for k, p in enumerate(partes): caixa(ax, x+(k-(len(partes)-1)/2)*4.8, 71.6, 4, 3.8, str(p), c, 'white', fs=9.6, z=5)
        if i < 3: seta(ax, (x+11.9, 77.3), (P[i+1][0]-11.9, 77.3), ms=11)
    ax.text(17, 71.6, 'nenhum dado usado ainda', fontsize=8.8, color=SEC, ha='center', va='center', zorder=5); ax.text(99.5, 71.9, num(100*ac[0], 1)+'%', fontsize=13, weight='bold', ha='center', va='center', zorder=5)
    # B: as cinco rodadas, só com o que muda de uma para outra
    painel(ax, 3, 22.5, 110, 41.5, 'B. As cinco rodadas', 'cada uma repete os passos 1 a 4 com um modelo novo; só muda a parte que fica para o teste')
    X = [25+i*10.6 for i in range(5)]
    for i, x in enumerate(X): ax.text(x, 54.4, f'parte {i+1}', ha='center', va='center', fontsize=9.4, color=SEC)
    ax.text(88, 54.4, 'erros no teste', ha='center', va='center', fontsize=9.4, color=SEC); ax.text(104.5, 54.4, 'nota', ha='center', va='center', fontsize=9.8, weight='bold')
    for r in range(5):
        y = 49.6-r*5.7; ax.text(6, y, f'rodada {r+1}', fontsize=10, va='center')
        for i, x in enumerate(X): t = i == r; caixa(ax, x, y, 9.6, 4, 'teste' if t else 'treino', LARANJA if t else AZUL, LARANJA_C if t else AZUL_C, fs=9, weight='bold' if t else 'normal')
        seta(ax, (73.6, y), (78.4, y), ms=9); ax.text(88, y, f'{erros[r]} de {n[r]} exames', ha='center', va='center', fontsize=9.6); ax.text(104.5, y, num(100*ac[r], 1)+'%', ha='center', va='center', fontsize=11, weight='bold')
    # C: o que fica no fim
    painel(ax, 3, 2.5, 110, 18, 'C. Depois das rodadas')
    caixa(ax, 28.5, 9.3, 46, 9, f'média das 5 notas = {num(m, 1)}%\né a nota da configuração, não de um modelo', VERDE, VERDE_C, fs=10, linespacing=1.5)
    seta(ax, (52.2, 9.3), (62.8, 9.3)); ax.text(57.4, 11.3, 'se for boa', fontsize=9.4, color=SEC, ha='center', va='center')
    caixa(ax, 87.2, 9.3, 48, 9, 'modelo final: treina do zero com as 5 partes\né ele que vai para o uso', AZUL, AZUL_C, fs=10, linespacing=1.5)
    salva(fig, 'validacao_cruzada.png')

# ---- 2.11: walk-forward
def walk():
    fig, ax = tela(11.6, 8.6, 'Walk-forward: treina no passado, prevê o próximo ponto', 'cada quadrado é um instante da série, do mais antigo para o mais novo')
    for py, t, s, ini, rod in ((40.5, 'Janela que cresce', 'o treino usa tudo o que já aconteceu', lambda r: 1, 'cada rodada treina de novo; o ponto previsto numa rodada entra no treino da seguinte'), (2.5, 'Janela de tamanho fixo', 'o treino usa só os 10 instantes mais recentes', lambda r: r+1, 'o instante mais antigo sai do treino a cada rodada; no fim, tira-se a média dos erros')):
        painel(ax, 3, py, 110, 35.5, t, s); ax.text(91.5, py+31, 'o que acontece com os pesos', fontsize=9.8, weight='bold', va='center', ha='center')
        ax.text(6, py+2.6, rod, fontsize=9.6, color=SEC, va='center')
        for r in range(4):
            y = py+25.5-r*6.1; ax.text(6, y, f'rodada {r+1}', fontsize=9.8, va='center')
            for k in range(1, 15):
                x = 17+k*3.6; tr, te = ini(r) <= k <= 10+r, k == 11+r; c, f = (LARANJA, LARANJA_C) if te else (AZUL, AZUL_C) if tr else (BORDA, 'white'); caixa(ax, x, y, 3.1, 3.7, str(k), c, f, fs=8.4, weight='bold' if te else 'normal', color=TINTA if tr or te else '#8a95a1')
            seta(ax, (69.3, y), (71.2, y), ms=8); caixa(ax, 80.6, y, 18.2, 4.3, f'ajusta com {ini(r)} a {10+r}, lote a lote', VERDE, VERDE_C, fs=7.6); seta(ax, (90, y), (91.9, y), ms=8); caixa(ax, 101.8, y, 19.2, 4.3, f'congela, prevê o {11+r}, mede o erro', LARANJA, LARANJA_C, fs=7.6)
    salva(fig, 'walk_forward.png')
if __name__ == '__main__':
    import sys
    for f in (neuronio, cadeia, perda, por_peso, ciclo_completo, cruzada, walk):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
