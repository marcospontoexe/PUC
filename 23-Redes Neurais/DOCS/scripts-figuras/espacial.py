# Mostra o que é "considerar a estrutura espacial": treina MLP e CNN no MNIST normal e no MNIST
# com os pixels embaralhados (a mesma troca de lugares em todas as imagens). 3 sementes.
# Cada rede treinada é testada nos dois tipos de imagem. "MLP normal" = treino e teste normais;
# "MLP normal, teste embaralhado" = a mesma rede, sem novo treino, vendo imagens embaralhadas.
import json, os, numpy as np
os.environ.setdefault('TF_CPP_MIN_LOG_LEVEL', '3'); os.environ.setdefault('TF_ENABLE_ONEDNN_OPTS', '0')
import keras
from keras import layers as K
d = np.load(os.path.expanduser('~/.keras/datasets/mnist.npz'))
Xa, ya, Xt, yt = d['x_train'][:10000]/255., d['y_train'][:10000], d['x_test']/255., d['y_test']
perm = np.random.default_rng(0).permutation(784)
emb = lambda x: x.reshape(len(x), -1)[:, perm].reshape(-1, 28, 28)
def mlp(): return keras.Sequential([keras.Input((28, 28, 1)), K.Flatten(), K.Dense(64, 'relu'), K.Dense(10, 'softmax')])
def cnn(): return keras.Sequential([keras.Input((28, 28, 1)), K.Conv2D(16, 3, activation='relu'), K.MaxPooling2D(), K.Conv2D(32, 3, activation='relu'), K.MaxPooling2D(), K.Flatten(), K.Dense(10, 'softmax')])
R = {}
for nome, f in dict(MLP=mlp, CNN=cnn).items():
    for modo, g in dict(normal=lambda x: x, embaralhado=emb).items():
        a, b = [], []
        outro, h = ('embaralhado', emb) if modo == 'normal' else ('normal', lambda x: x)   # o tipo que não entrou no treino
        for s in range(3):
            keras.utils.set_random_seed(s); m = f()
            m.compile(loss='sparse_categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
            m.fit(g(Xa)[..., None], ya, epochs=4, batch_size=64, verbose=0)
            a.append(m.evaluate(g(Xt)[..., None], yt, verbose=0, batch_size=500)[1])
            b.append(m.evaluate(h(Xt)[..., None], yt, verbose=0, batch_size=500)[1])
        R[f'{nome} {modo}'] = a; R[f'{nome} {modo}, teste {outro}'] = b
        print(nome, 'treino', modo, 'teste', outro, np.round(b, 4), 'media', round(np.mean(b), 4), flush=True)
        print(nome, modo, np.round(a, 4), 'media', round(np.mean(a), 4), 'params', m.count_params(), flush=True)
i = int(np.where(d['y_test'] == 4)[0][0]); R['digito'] = d['x_test'][i].tolist(); R['perm'] = perm.tolist(); R['indice'] = i
json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'espacial.json'), 'w'))
