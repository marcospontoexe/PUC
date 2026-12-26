# Executa os blocos ```python do documento, com o preparo mínimo que o texto diz já existir.
# uso: roda_trechos.py doc.md keras|numpy
import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
blocos = re.findall(r'```python\n(.*?)```', t, re.S)
usa_tf = lambda b: 'tensorflow' in b
print('blocos', len(blocos))
import numpy as np
if sys.argv[2] == 'keras':
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Dense
    ns = {'model': Sequential()}
    rng = np.random.default_rng(0)
    ns['X_train'], ns['y_train'] = rng.random((60, 8)), rng.random((60, 1))
    for b in filter(usa_tf, blocos):
        if 'model.fit' in b:
            ns['model'].add(Dense(1)); ns['model'].compile(loss='mse', optimizer='adam')
            b = b.replace('callbacks=[es]', 'callbacks=[es], verbose=0').replace('epochs=200', 'epochs=15')
        exec(b, ns); print('ok:', b.strip().splitlines()[-1][:80])
else:
    import pandas as pd
    ns = {'data': pd.DataFrame({'Cilindrada': [1.6, 3.6], 'Eficiencia': [12.0, 7.0], 'CO2': [150, 160], 'Outra': [0, 0]}),
          'imagem_cinza': np.zeros((28, 28, 1)), 'imagem_colorida': np.zeros((224, 224, 3)), 'saida_conv': np.zeros((26, 26, 32))}
    for b in blocos:
        if usa_tf(b): continue
        exec(b, ns); print('ok:', b.strip().splitlines()[-1][:80])
    print(ns['inshape1'], ns['inshape2'], ns['inshape3'], ns['combinacao3'].shape)
