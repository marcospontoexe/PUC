# Refaz os números que entraram no Resumo em 2026-12-27 e 2026-12-29: curvas de perda (2.7), ReLU (2.10),
# alpha da L1 e da L2 e as cinco rodadas da validação cruzada (2.11). Roda em poucos segundos.
import warnings; warnings.filterwarnings('ignore')
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LinearRegression, Lasso, Ridge
from sklearn.model_selection import StratifiedKFold
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler

# 2.7: o ponto (2; 0) está na curva da perda 2, entre as curvas desenhadas de 1,5 e 4
print('2.7  perda em (2; 0):', (2**2 + 15*0**2) / 2)

# 2.10: conta que chega à saída da rede da fruta, conforme os neurônios ocultos que ligam
W = np.array([[.5, -.2], [-.3, .6]]); b = np.array([.1, -.1]); v = np.array([.7, .9]); c = .05
for nome, x in (('fruta 0,8/0,3', [.8, .3]), ('fruta 0,2/0,9', [.2, .9])):
    lig = (W @ np.array(x) + b > 0) * 1
    print('2.10', nome, 'ligados', lig, 'pesos', ((v*lig) @ W).round(4), 'vies', round(float((v*lig) @ b + c), 4))
print('2.10 sem ReLU      pesos', (v @ W).round(4), 'vies', round(float(v @ b + c), 4))

# 2.11: peso da entrada 1 para cada alpha, com os mesmos dados de scripts-figuras/numeros.py
r = np.random.default_rng(3); X = r.normal(size=(40, 8)); X -= X.mean(0)
X = np.linalg.qr(X)[0] * np.sqrt(40)                       # entradas sem correlação entre si
y = X @ np.array([2.0, 0, 0, -1.5, 0, 1.0, 0, 0]) + r.normal(0, 1.0, 40)
print('2.11 sem penalidade:', LinearRegression().fit(X, y).coef_[0].round(2))
for nome, M, alphas in (('L1', Lasso, (.3, 1, 2)), ('L2', Ridge, (20,))):
    for a in alphas:
        w = M(alpha=a).fit(X, y).coef_; print(f'2.11 {nome} alpha {a}: peso {w[0]:.2f}, zerados {(w == 0).sum()}')

# 2.11: as cinco rodadas da figura validacao_cruzada, com tamanho do treino e do teste e número de erros
D = load_breast_cancer(); notas = []
for tr, te in StratifiedKFold(5, shuffle=True, random_state=0).split(D.data, D.target):
    sc = StandardScaler().fit(D.data[tr])                  # normaliza só com o treino da rodada
    m = MLPClassifier((8,), batch_size=32, max_iter=30, random_state=len(notas)).fit(sc.transform(D.data[tr]), D.target[tr])
    erros = int((m.predict(sc.transform(D.data[te])) != D.target[te]).sum()); notas.append(100 * (1 - erros/len(te)))
    print(f'2.11 rodada {len(notas)}: treino {len(tr)}, teste {len(te)}, erros {erros}, nota {notas[-1]:.1f}%')
print(f'2.11 media das notas: {np.mean(notas):.1f}%')
