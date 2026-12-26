# Figuras das seções 1.1, 1.2, 1.5, 2.2, 2.3 e 2.9.
from estilo import *
import numpy as np
D = dados()

# ---- 1.1: rede com uma camada oculta
def rede_exemplo():
    fig, ax = tela(11.6, 6.0, 'Uma rede MLP com uma camada oculta', 'exemplo: três medidas de uma fruta entram, e a rede diz se ela é maçã ou laranja')
    painel(ax, 3, 2.5, 110, 47.5)
    X = [32, 60, 88]; Y = [[36, 26, 16], [39.5, 30.5, 21.5, 12.5], [31, 21]]
    for i in (0, 1):
        for a in Y[i]:
            for b in Y[i+1]: ax.plot([X[i], X[i+1]], [a, b], color='#aeb8c4', lw=1.1, zorder=2)
    ax.plot([X[0], X[1]], [Y[0][0], Y[1][0]], color=LARANJA, lw=2.6, zorder=2.5)
    for y, t in zip(Y[0], ('massa', 'cor', 'diâmetro')):
        no(ax, X[0], y); ax.text(18, y, t, ha='right', va='center', fontsize=11); seta(ax, (19.5, y), (29.2, y))
    for y in Y[1]: no(ax, X[1], y)
    for y, t in zip(Y[2], ('maçã', 'laranja')):
        no(ax, X[2], y, cor=VERDE, fundo=VERDE_C); seta(ax, (90.8, y), (98, y)); ax.text(99.5, y, t, va='center', fontsize=11)
    for x, t, s in zip(X, ('Camada de entrada', 'Camada oculta', 'Camada de saída'), ('recebe os dados brutos', 'transforma a informação', 'produz o resultado')):
        ax.text(x, 46.6, t, ha='center', fontsize=12, weight='bold', va='center'); ax.text(x, 6.2, s, ha='center', fontsize=10, color=SEC, va='center')
    seta(ax, (42, 43.2), (45.5, 38.2), cor=LARANJA, lw=1.3)
    ax.text(41.6, 43.6, 'peso (sinapse)', ha='right', va='center', fontsize=10.5, weight='bold')
    ax.text(74, 43.4, 'cada linha é um peso:\n3 × 4 + 4 × 2 = 20 pesos', ha='center', va='center', fontsize=10, color=SEC, linespacing=1.4)
    salva(fig, 'rede_mlp_exemplo.png')

# ---- 1.2: o ciclo do treinamento
def ciclo():
    W, H = 11.6, 6.2; fig, ax = tela(W, H, 'Como a rede aprende: errar, medir o erro e corrigir', 'os números são os passos da lista desta seção')
    painel(ax, 3, 2.5, 66, 49.5, 'O ciclo'); painel(ax, 71.5, 2.5, 41.5, 49.5, 'O erro ao longo do treino', 'rede de 9 parâmetros, 200 frutas simuladas')
    b = {1: (13, 36, 15, 11, 'Dados\nentram'), 2: (36, 36, 19, 11, 'Camadas calculam\nusando os pesos'), 3: (59, 36, 14, 11, 'Previsão'),
         4: (59, 13, 15, 11, 'Função de perda\nmede o erro'), 5: (36, 13, 19, 11, 'Pesos são\najustados')}
    for n, (x, y, w, h, t) in b.items():
        c, f = (AZUL, AZUL_C) if n < 4 else (LARANJA, LARANJA_C)
        caixa(ax, x, y, w, h, t, c, f, fs=10); no(ax, x-w/2, y+h/2, 1.7, str(n), c, 'white', fs=10, weight='bold')
    seta(ax, (20.5, 36), (26.2, 36), AZUL, 2); seta(ax, (45.5, 36), (51.8, 36), AZUL, 2); seta(ax, (59, 30.5), (59, 18.9), LARANJA, 2)
    seta(ax, (51.5, 13), (45.8, 13), LARANJA, 2); seta(ax, (36, 18.5), (36, 30.2), LARANJA, 2)
    no(ax, 36, 24.4, 1.7, '6', LARANJA, 'white', fs=10, weight='bold'); ax.text(34, 24.4, 'repete com\nos pesos novos', ha='right', va='center', fontsize=9.6)
    caixa(ax, 13, 13, 14, 8, 'valor real\n(resposta certa)', SEC, 'white', fs=9.2)
    ax.plot([13, 13, 59], [9, 5, 5], color=SEC, lw=1.4, zorder=2); seta(ax, (59, 5), (59, 7.3), SEC, 1.4)
    c = D['curva']; a = grafico(fig, W, H, 78.5, 10, 31, 33); a.plot(range(41), c, color=AZUL, lw=2)
    a.set(xlim=(0, 41), ylim=(0, .8), xlabel='épocas', ylabel='perda'); virgula(a, 1, 'y')
    a.plot([0, 40], [c[0], c[40]], 'o', color=AZUL, ms=8, mec='white', mew=1.5, clip_on=False)
    a.text(2.6, .70, f'início: {num(c[0])}', fontsize=9.5); a.text(39.5, .19, f'fim: {num(c[40])}', fontsize=9.5, ha='right')
    a.text(20.5, .44, 'daqui em diante quase\nnão melhora: já é satisfatório', fontsize=9, color=SEC, ha='center', linespacing=1.4)
    a.annotate('', (20, .305), (20, .415), arrowprops=dict(arrowstyle='-|>', color=SEC, lw=1.3))
    print('curva por época', [round(c[i], 3) for i in (0, 5, 10, 15, 20, 30, 40)]); salva(fig, 'ciclo_treinamento.png')

# ---- 1.5: estrutura espacial
def espacial():
    E = dados('espacial.json'); W, H = 11.6, 5.6; img = np.array(E['digito']); emb = img.reshape(-1)[E['perm']].reshape(28, 28)
    fig, ax = tela(W, H, 'O que é considerar a estrutura espacial', 'a mesma imagem com os pixels trocados de lugar: nada se perdeu, só a posição')
    painel(ax, 3, 2.5, 60, 43.5, 'O que muda na imagem'); painel(ax, 65.5, 2.5, 47.5, 43.5, 'O que muda no acerto', 'MNIST: acerto nas imagens de teste, média de 3 treinos')
    for x, m, t in ((6, img, 'original'), (35.5, emb, 'os mesmos 784 pixels, embaralhados')):
        a = fig.add_axes([x/116, 9/56, 24.5/116, 24.5/56]); a.imshow(m, cmap='Greys', interpolation='nearest'); a.set(xticks=[], yticks=[]); a.set_zorder(3)
        ax.text(x+12.25, 37, t, ha='center', fontsize=10, va='center')
    seta(ax, (31.3, 21), (34.9, 21), SEC, 2); ax.text(33, 5.7, 'todas as imagens embaralhadas usam a mesma troca de lugares', ha='center', fontsize=9.4, color=SEC, va='center')
    a = grafico(fig, W, H, 73.5, 5, 31, 33.5, None); m = {k: 100*np.mean(E[k]) for k in E if ' ' in k}; print({k: round(v, 2) for k, v in m.items()})
    # cada situação: título e a chave dos resultados em espacial.json
    casos = (('1. Treino e teste com a original', 'normal'), ('2. Treino e teste com a embaralhada (rede nova)', 'embaralhado'),
        ('3. Treino com a original, teste com a embaralhada', 'normal, teste embaralhado'))
    for g, (tit, chave) in enumerate(casos):
        b = (2-g)*3.1; a.text(-19, b+1.95, tit, fontsize=9.6, weight='bold', va='center')
        a.plot([0, 0], [b-.45, b+1.45], color=EIXO, lw=1, zorder=4)   # base das barras, sem cortar o título
        for y, n, c in ((b+1, 'MLP', AZUL), (b, 'CNN', VERDE)):
            v = m[f'{n} {chave}']; a.barh(y, v, .62, color=c, zorder=3)
            a.text(-2.5, y, n, fontsize=9.6, ha='right', va='center'); a.text(v+2, y, num(v, 1)+'%', fontsize=9.6, va='center')
    a.text(32, .5, 'nível do chute: são 10 dígitos,\n1 chance em 10 de acertar', fontsize=9.4, color=SEC, va='center', linespacing=1.4)
    a.set(xlim=(0, 100), ylim=(-.6, 8.7), xticks=[], yticks=[]); a.spines[['bottom', 'left']].set_visible(False)
    salva(fig, 'estrutura_espacial.png')

# ---- 2.2: ida e volta
def ida_volta():
    fig, ax = tela(11.6, 5.8, 'A MLP em funcionamento: os dados vão, o erro volta', 'rede com 2 entradas, 2 neurônios ocultos e 1 saída: esta fruta é uma maçã?')
    painel(ax, 3, 2.5, 110, 45.5); X = [30, 54, 78]; Y = [[30, 19], [30, 19], [24.5]]
    for i in (0, 1):
        for a in Y[i]:
            for b in Y[i+1]: ax.plot([X[i], X[i+1]], [a, b], color='#aeb8c4', lw=1.3, zorder=2)
    for y, t in zip(Y[0], ('massa = 0,8', 'cor = 0,3')):
        ax.add_patch(Rectangle((X[0]-2.4, y-2.4), 4.8, 4.8, fc='white', ec=SEC, lw=1.6, zorder=4)); ax.text(17.5, y, t, ha='right', va='center', fontsize=10.5); seta(ax, (18.8, y), (27.2, y))
    for x, l in ((X[1], Y[1]), (X[2], Y[2])):
        for y in l: no(ax, x, y, 3.3, 'Σ | f', fs=10)
    seta(ax, (81.5, 24.5), (87, 24.5)); caixa(ax, 94, 27.6, 13, 5, 'previsão: 0,59', AZUL, AZUL_C, fs=9.6); caixa(ax, 94, 21, 13, 5, 'certo: 1 (maçã)', VERDE, VERDE_C, fs=9.6)
    seta(ax, (20, 40), (100, 40), AZUL, 3, ms=18); ax.text(60, 42.4, 'ida (forward pass): cada camada calcula e passa adiante, até sair a previsão', ha='center', va='center', fontsize=10.5, weight='bold')
    seta(ax, (100, 11.2), (20, 11.2), LARANJA, 3, ms=18); ax.text(60, 8.6, 'volta (backpropagation): a diferença entre previsão e resposta diz quanto corrigir em cada peso', ha='center', va='center', fontsize=10.5, weight='bold')
    ax.text(X[0], 35.2, 'entrada: só repassa', ha='center', fontsize=9.6, color=SEC, va='center'); ax.text(66, 35.2, 'neurônios: soma ponderada (Σ) e ativação (f)', ha='center', fontsize=9.6, color=SEC, va='center')
    salva(fig, 'mlp_ida_e_volta.png')

# ---- 2.3: fully connected
def ligacoes():
    fig, ax = tela(11.6, 6.0, 'Totalmente conectada: ligada a todos da camada vizinha', 'um neurônio em destaque para seguir as ligações dele')
    painel(ax, 3, 2.5, 64, 47.5, 'MLP: ligação com todos'); painel(ax, 69.5, 2.5, 43.5, 47.5, 'Para comparar: ligação local', 'como na CNN: cada um vê só um trecho')
    X = [14, 35, 56]; Y = [np.linspace(35, 14, 4), np.linspace(38.5, 10.5, 5), np.linspace(31.5, 17.5, 3)]; s = 2
    for i in (0, 1):
        for p, a in enumerate(Y[i]):
            for q, b in enumerate(Y[i+1]):
                d = (i == 0 and q == s) or (i == 1 and p == s); ax.plot([X[i], X[i+1]], [a, b], color=(AZUL if i == 0 else LARANJA) if d else '#d3dae3', lw=2 if d else 1, zorder=2.5 if d else 2)
    for i, l in enumerate(Y):
        for q, y in enumerate(l): no(ax, X[i], y, 2, cor=AZUL if (i, q) == (1, s) else SEC, fundo=AZUL if (i, q) == (1, s) else 'white')
    for x, t in zip(X, ('entrada (4)', 'oculta (5)', 'saída (3)')): ax.text(x, 42.4, t, ha='center', fontsize=10, color=SEC, va='center')
    ax.text(24.5, 7.4, 'recebe das 4 entradas', ha='center', fontsize=9.6, va='center'); ax.text(46.5, 7.4, 'envia às 3 saídas', ha='center', fontsize=9.6, va='center')
    ax.text(35, 4.6, '4 × 5 + 5 × 3 = 35 pesos, mais 8 vieses (um por neurônio)', ha='center', fontsize=9.6, weight='bold', va='center')
    A, B = np.linspace(37, 12, 6), np.linspace(32, 17, 4); s = 1
    for q, b in enumerate(B):
        for k in range(3): ax.plot([80, 102], [A[q+k], b], color=AZUL if q == s else '#d3dae3', lw=2 if q == s else 1, zorder=2.5 if q == s else 2)
    for y in A: no(ax, 80, y, 2, cor=SEC, fundo='white')
    for q, y in enumerate(B): no(ax, 102, y, 2, cor=AZUL if q == s else SEC, fundo=AZUL if q == s else 'white')
    ax.text(91.2, 7.4, 'cada neurônio recebe de 3 entradas vizinhas', ha='center', fontsize=9.6, va='center'); ax.text(91.2, 4.6, '4 × 3 = 12 ligações, em vez de 6 × 4 = 24', ha='center', fontsize=9.6, weight='bold', va='center')
    salva(fig, 'totalmente_conectada.png')

# ---- 2.9: épocas e lotes
def epocas():
    fig, ax = tela(11.6, 7.4, 'Base, lote e época no exemplo de 20 elementos', '70% treino, lote de 2 e 7 épocas'); q = lambda x, y, c, f, t='', l=3.6: caixa(ax, x, y, l, l, t, c, f, fs=9)
    painel(ax, 3, 47.5, 110, 16.5, '1. A base é dividida'); painel(ax, 3, 24.5, 110, 21, '2. Uma época: os 14 elementos passam uma vez, de 2 em 2'); painel(ax, 3, 2.5, 110, 20, '3. O treino todo: 7 épocas')
    for i in range(20): q(12 + i*4.7 + (2.5 if i > 13 else 0), 55.4, AZUL if i < 14 else SEC, AZUL_C if i < 14 else 'white', str(i+1))
    ax.text(42.5, 50.8, '14 de treino', ha='center', fontsize=10, va='center'); ax.text(92, 50.8, '6 de teste: não ajustam peso nenhum', ha='center', fontsize=10, va='center')
    for l in range(7):
        x = 13 + l*14.8; ax.add_patch(FancyBboxPatch((x-5.2, 34), 10.4, 6, boxstyle='round,pad=0,rounding_size=.8', fc='white', ec=BORDA, lw=1.2, zorder=2))
        q(x-2.3, 37, AZUL, AZUL_C, str(2*l+1)); q(x+2.3, 37, AZUL, AZUL_C, str(2*l+2)); seta(ax, (x, 33.6), (x, 30.6), LARANJA, 1.8, ms=11)
        caixa(ax, x, 28.6, 10.4, 3.4, 'ajusta pesos', LARANJA, LARANJA_C, fs=8.8)
        if l < 6: seta(ax, (x+5.5, 28.6), (x+9.3, 28.6), LARANJA, 1.4, ms=9)
    for e in range(7):
        x = 13 + e*11; ax.text(x, 15.2, f'época {e+1}', ha='center', fontsize=9.6, va='center')
        for l in range(7): ax.add_patch(Circle((x-3.9+l*1.3, 11.8), .5, fc=LARANJA, ec='none', zorder=3))
        ax.text(x, 8.6, f'{7*(e+1)}', ha='center', fontsize=9.6, color=SEC, va='center')
    ax.text(92.5, 13, '7 épocas × 7 lotes\n= 49 atualizações', fontsize=11.5, weight='bold', va='center', linespacing=1.4)
    ax.add_patch(Circle((9.1, 5.2), .5, fc=LARANJA, ec='none', zorder=3)); ax.text(10.6, 5.2, 'uma atualização dos pesos; embaixo, o total acumulado', fontsize=9.6, color=SEC, va='center')
    salva(fig, 'epocas_e_lotes.png')
if __name__ == '__main__':
    import sys
    for f in (rede_exemplo, ciclo, espacial, ida_volta, ligacoes, epocas):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f()
