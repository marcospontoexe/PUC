# Calcula todos os números usados nas figuras das unidades 1 e 2 e grava em numeros.json.
# Os gradientes e os passos dos otimizadores são conferidos contra o TensorFlow/Keras.
import json, os, sys
import numpy as np
os.environ.setdefault('TF_CPP_MIN_LOG_LEVEL', '3'); os.environ.setdefault('TF_ENABLE_ONEDNN_OPTS', '0')
AQUI = os.path.dirname(os.path.abspath(__file__))
R = {}
sig = lambda z: 1 / (1 + np.exp(-z))
relu = lambda z: np.maximum(z, 0)

# ---------- rede da fruta: 2 entradas, 2 ocultos (ReLU), 1 saída (sigmoid) ----------
W1 = np.array([[0.5, -0.3], [-0.2, 0.6]])   # linhas: x1, x2; colunas: h1, h2
b1 = np.array([0.1, -0.1]); W2 = np.array([[0.7], [0.9]]); b2 = np.array([0.05])
X = np.array([[0.8, 0.3], [0.2, 0.9]]); Y = np.array([1.0, 0.0])

def passa(x, W1, b1, W2, b2):
    z1 = x @ W1 + b1; a1 = relu(z1); z2 = (a1 @ W2 + b2)[0]; return z1, a1, z2, sig(z2)
def perda(yh, y): return -(y * np.log(yh) + (1 - y) * np.log(1 - yh))
def grads(x, y):
    z1, a1, z2, yh = passa(x, W1, b1, W2, b2)
    d2 = (-(y / yh) + (1 - y) / (1 - yh)) * yh * (1 - yh)      # derivada da perda x derivada da sigmoid
    d1 = d2 * W2[:, 0] * (z1 > 0)
    return dict(z1=z1.tolist(), a1=a1.tolist(), z2=z2, yh=yh, L=perda(yh, y), d2=d2,
                g=[x[0]*d1[0], x[1]*d1[0], d1[0], x[0]*d1[1], x[1]*d1[1], d1[1], a1[0]*d2, a1[1]*d2, d2])
am = [grads(x, y) for x, y in zip(X, Y)]
G = np.array([a['g'] for a in am]); media = G.mean(0)
p0 = np.array([0.5, -0.2, 0.1, -0.3, 0.6, -0.1, 0.7, 0.9, 0.05]); lr = 0.1; p1 = p0 - lr * media
desmonta = lambda p: (np.array([[p[0], p[3]], [p[1], p[4]]]), p[[2, 5]], p[[6, 7]].reshape(2, 1), p[[8]])
Lb = lambda p: float(np.mean([perda(passa(x, *desmonta(p))[3], y) for x, y in zip(X, Y)]))
R['fruta'] = dict(amostras=am, media=media.tolist(), antes=p0.tolist(), depois=p1.tolist(), perda_antes=Lb(p0), perda_depois=Lb(p1))

import tensorflow as tf
v = [tf.Variable(a, dtype=tf.float64) for a in (W1, b1, W2, b2)]
with tf.GradientTape() as t:
    yh = tf.sigmoid(tf.nn.relu(X @ v[0] + v[1]) @ v[2] + v[3])[:, 0]
    L = tf.reduce_mean(-(Y * tf.math.log(yh) + (1 - Y) * tf.math.log(1 - yh)))
g = [k.numpy() for k in t.gradient(L, v)]
tfv = np.array([g[0][0, 0], g[0][1, 0], g[1][0], g[0][0, 1], g[0][1, 1], g[1][1], g[2][0, 0], g[2][1, 0], g[3][0]])
print('dif. máxima para o TensorFlow', np.abs(tfv - media).max(), 'perda', float(L), Lb(p0), '->', Lb(p1))
for n, a in zip('12', am): print('amostra', n, {k: np.round(a[k], 4) for k in ('z1', 'a1', 'z2', 'yh', 'L', 'd2')}, np.round(a['g'], 4))
print('media', np.round(media, 4)); print('depois', np.round(p1, 4))

# ---------- cadeia do peso w (x1 -> h1), amostra 1 ----------
a = am[0]; yh = a['yh']
fat = [0.8, 1.0, 0.7, yh * (1 - yh), -1 / yh]
q = p0.copy(); q[0] += 0.01
z1, a1, z2, yy = passa(X[0], *desmonta(q))
print('fatores', np.round(fat, 4), 'produto', np.prod(fat), 'w 0,50->0,51: perda', a['L'], '->', float(perda(yy, 1)), 'dif', float(perda(yy, 1)) - a['L'])
print('ultimo peso', np.prod([a['a1'][0], fat[3], fat[4]]))
R['cadeia'] = dict(fatores=fat, produto=float(np.prod(fat)))

# ---------- derivada da ativação ----------
for z in (-4, 0, 0.358, 4):
    s = sig(z); print('z', z, 'yh', round(s, 4), "s'", round(s*(1-s), 4), 'y=1: BCE', round(-1/s*s*(1-s), 4), 'MSE', round(2*(s-1)*s*(1-s), 4))
print('z 0,358 -> 0,458: yh', sig(.358), sig(.458), sig(.458)-sig(.358), 'perda', perda(sig(.358), 1), perda(sig(.458), 1))
print('perdas y=1', {p: round(float(perda(p, 1)), 3) for p in (.1, .3, .5, .589, .8, .9, .99)}, 'y=0, 0,589:', perda(.589, 0))
l = np.array([2, 1, .1]); print('softmax', np.exp(l) / np.exp(l).sum())

# ---------- taxa de aprendizado em L = (w-2)^2, começo em w = -2 ----------
R['taxa'] = {}
for e in (0.02, 0.3, 0.95, 1.05):
    w = [-2.0]
    for _ in range(10): w.append(w[-1] - e * 2 * (w[-1] - 2))
    R['taxa'][str(e)] = w; print('eta', e, 'w apos 10', round(w[-1], 4), 'perda', round((w[-1]-2)**2, 5), np.round(w[:4], 3))

# ---------- otimizadores: passo / taxa para dois pesos ----------
n = 20; gA = np.array([4.0 if i % 2 == 0 else -3.6 for i in range(n)]); gB = np.full(n, 0.04)
def passos(g, qual):
    m = v = 0.0; out = []
    for t, x in enumerate(g, 1):
        if qual == 'sgd': out.append(x)
        elif qual == 'rms': v = .9*v + .1*x*x; out.append(x / (np.sqrt(v) + 1e-7))
        else: m = .9*m + .1*x; v = .999*v + .001*x*x; out.append((m/(1-.9**t)) / (np.sqrt(v/(1-.999**t)) + 1e-7))
    return np.array(out)
P = {k: [passos(gA, k), passos(gB, k)] for k in ('sgd', 'rms', 'adam')}
import keras
for k, o in dict(sgd=keras.optimizers.SGD(1.0), rms=keras.optimizers.RMSprop(1.0), adam=keras.optimizers.Adam(1.0)).items():
    v = keras.Variable(np.zeros(2), dtype='float64'); o.build([v]); ant = np.zeros(2); dif = 0
    for i in range(n):
        o.apply([keras.ops.convert_to_tensor([gA[i], gB[i]], dtype='float64')], [v]); at = np.array(v)
        dif = max(dif, np.abs((ant - at) - [P[k][0][i], P[k][1][i]]).max()); ant = at
    print(k, 'dif. máxima para o Keras', dif, 'peso A', np.round(P[k][0][[0, 1, 18, 19]], 3), 'B', np.round(P[k][1][[0, 1, 18, 19]], 3), 'soma A', P[k][0].sum().round(2), 'B', P[k][1].sum().round(2))
R['passos'] = {k: [x.tolist() for x in v] for k, v in P.items()}; R['gA'], R['gB'] = gA.tolist(), gB.tolist()

# ---------- trajetórias num vale alongado L = (w1^2 + 15 w2^2)/2 ----------
R['traj'] = {}
for k, e in dict(SGD=0.12, Adagrad=1.0, RMSprop=0.2, Adam=0.5).items():
    w = np.array([-4.0, 1.5]); m = np.zeros(2); v = np.zeros(2); tr = [w.copy()]
    for t in range(1, 31):
        g = w * [1, 15]
        if k == 'SGD': d = g
        elif k == 'Adagrad': v += g*g; d = g / (np.sqrt(v) + 1e-7)
        elif k == 'RMSprop': v = .9*v + .1*g*g; d = g / (np.sqrt(v) + 1e-7)
        else: m = .9*m + .1*g; v = .999*v + .001*g*g; d = (m/(1-.9**t)) / (np.sqrt(v/(1-.999**t)) + 1e-7)
        w = w - e * d; tr.append(w.copy())
    tr = np.array(tr); R['traj'][k] = dict(lr=e, w=tr.tolist()); print(k, e, 'final', np.round(tr[-1], 3), 'perda', round(float((tr[-1]**2 @ [1, 15]) / 2), 4))

# ---------- L1 e L2: um neurônio linear com 8 entradas, só 3 importam ----------
from sklearn.linear_model import LinearRegression, Lasso, Ridge
r = np.random.default_rng(3); XX = r.normal(size=(40, 8)); XX -= XX.mean(0)
XX = np.linalg.qr(XX)[0] * np.sqrt(40)   # atributos sem correlação entre si
real = np.array([2.0, 0, 0, -1.5, 0, 1.0, 0, 0])
yy = XX @ real + r.normal(0, 1.0, 40)
R['reg'] = dict(real=real.tolist(), sem=LinearRegression().fit(XX, yy).coef_.tolist(), l1=Lasso(alpha=.3).fit(XX, yy).coef_.tolist(), l2=Ridge(alpha=20).fit(XX, yy).coef_.tolist())
for k, x in R['reg'].items(): print(k, np.round(x, 2))

# ---------- validação cruzada de verdade ----------
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import StratifiedKFold
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
D = load_breast_cancer(); ac = []; pesos = []
for tr, te in StratifiedKFold(5, shuffle=True, random_state=0).split(D.data, D.target):
    sc = StandardScaler().fit(D.data[tr])
    m = MLPClassifier((8,), batch_size=32, max_iter=30, random_state=len(ac)).fit(sc.transform(D.data[tr]), D.target[tr])
    ac.append(m.score(sc.transform(D.data[te]), D.target[te])); pesos.append(m.coefs_[0][0, 0])
print('k-fold', np.round(ac, 4), 'media', np.mean(ac), 'desvio', np.std(ac), 'n', len(D.target), 'um peso em cada rodada', np.round(pesos, 3))
R['kfold'] = ac

# ---------- curva de treino da rede da fruta (200 frutas simuladas) ----------
r = np.random.default_rng(1); F = r.random((200, 2)); alvo = ((F[:, 0] + F[:, 1] + r.normal(0, .15, 200)) > 1).astype(float)
keras.utils.set_random_seed(4)
mod = keras.Sequential([keras.Input((2,)), keras.layers.Dense(2, 'relu'), keras.layers.Dense(1, 'sigmoid')])
mod.compile(loss='binary_crossentropy', optimizer=keras.optimizers.SGD(0.3))
L0 = mod.evaluate(F, alvo, verbose=0); h = mod.fit(F, alvo, epochs=40, batch_size=20, verbose=0).history['loss']
R['curva'] = [L0] + h; print('curva', np.round([L0] + h[:3] + h[-3:], 3), 'params', mod.count_params())
json.dump(R, open(os.path.join(AQUI, 'numeros.json'), 'w'), indent=1)
