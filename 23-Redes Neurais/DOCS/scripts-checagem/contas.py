# Refaz, de forma independente do texto, as contas do Resumo que não dependem de treinos.
import numpy as np
from math import exp, log, tanh, sqrt, acos, degrees
s = lambda z: 1/(1+exp(-z))
print('softmax', [round(exp(v)/sum(exp(k) for k in (2,1,.1)),4) for v in (2,1,.1)], 'CE', round(-log(.659),3), round(-log(.099),3))
print('bce .9', round(-log(.9),3), round(-log(.1),3), 'ln.5', round(-log(.5),3))
f = lambda a,b,c=0: (a*a+15*b*b+5*c*c)/2
print('P,Q', f(-4,0), f(-1,1), 'passos', f(1,0), f(0,1))
# origem da fórmula: neurônio de 2 entradas, MSE, resposta 0, com médias de x1²=0,5, x2²=7,5 e x1·x2=0
x1=np.array([1,1,-1,-1])*sqrt(.5); x2=np.array([1,-1,1,-1])*sqrt(7.5)
for w in [(-4,1.5),(-1,1),(.3,-.7)]:
    print('MSE neurônio', w, round(float(np.mean((w[0]*x1+w[1]*x2)**2)),6), f(*w))
print('razão das escalas', sqrt(15), 'x1', x1[0], 'x2', x2[0])
# derivada com e sem o ÷2
h=1e-6; print('grad', (f(-4+h,1.5)-f(-4-h,1.5))/(2*h), (f(-4,1.5+h)-f(-4,1.5-h))/(2*h))
# rede da fruta
def rede(p,x,y):
    w1,w2,b1,w3,w4,b2,v1,v2,bs=p
    h1=max(0,w1*x[0]+w2*x[1]+b1); h2=max(0,w3*x[0]+w4*x[1]+b2)
    yh=s(h1*v1+h2*v2+bs); return -(y*log(yh)+(1-y)*log(1-yh)), yh, h1, h2
p=[.5,-.2,.1,-.3,.6,-.1,.7,.9,.05]; F=[((.8,.3),1),((.2,.9),0)]
for x,y in F: print('fruta', [round(v,4) for v in rede(p,x,y)])
g=[]
for i in range(9):
    a=p.copy();b=p.copy();a[i]+=h;b[i]-=h
    g.append([(rede(a,x,y)[0]-rede(b,x,y)[0])/(2*h) for x,y in F])
g=np.array(g); m=g.mean(1); print('grads', g.round(3).tolist()); print('media', m.round(3))
q=(np.array(p)-.1*m).tolist(); print('perda lote', round(np.mean([rede(p,*k)[0] for k in F]),4), '->', round(np.mean([rede(q,*k)[0] for k in F]),4), 'w', round(q[0],4))
print('w .51', round(rede([.51]+p[1:],*F[0])[0],4), 'saturada', round(s(-4)-1,3), round(2*(s(-4)-1)*s(-4)*(1-s(-4)),3))
print('taxas', [(e, round(-2+e*8,2), round(16*(1-2*e)**12,4)) for e in (.02,.3,.95,1.05)])
print('kfold', round(np.mean([95.6,97.4,96.5,96.5,98.2]),2), round(np.mean([.205,-.171,-.22,.211,.479]),3))
print('params', 784*64+64+640+10, 785*397+398*10, 28*32, 320+18496+204928+1290, 18816/225034, 204928/225034, 18496/640)
# RNC
N={'A':(.2,.9),'B':(.6,.5),'C':(.5,.1)}
for v in [(.8,.3),(.25,.85),(.45,.15),(.55,.55)]: print('dist', v, {k: round(float(np.hypot(v[0]-n[0],v[1]-n[1])),3) for k,n in N.items()})
x=np.array([.2,.4])
for w in ((.4,.8),(.5,.1)):
    w=np.array(w); c=float(x@w/np.linalg.norm(x)/np.linalg.norm(w)); print('cos', round(float(np.linalg.norm(x-w)),3), round(c,3), round(degrees(acos(min(1,c))),1), round(sqrt(max(0,2*(1-c))),3))
print('esc', round(sqrt(4+100),2), round(sqrt(.4**2+(10/300)**2),3))
P=np.array(list(N.values())); t=(np.arange(2000)+.5)/2000; X=np.stack(np.meshgrid(t,t),-1).reshape(-1,2)
def venc(e): return np.argmin(sum(((X[:,k,None]-P[None,:,k])*e[k])**2 for k in (0,1)),1)
base=venc((1,1)); print('voronoi', np.round(np.bincount(base)/len(X)*100,1), [round(float((venc(e)!=base).mean()*100),1) for e in ((5,5),(.001,.001),(3,1),(1,1.5))])
w=np.array([.6,.5]); D=[(.78,.32),(.84,.26),(.81,.28)]
for k in range(90):
    w=w+.1*(np.array(D[k%3])-w)
    if k<3 or k==89: print('kohonen', k+1, w.round(3))
H=lambda d,sg: exp(-d*d/(2*sg*sg))
for sg in (3,2,1,.85,.5): print('h', sg, [round(H(d,sg),5) for d in range(6)])
for ep in (0,25,50,75,100): e=.5*exp(-ep/100); sg=2*exp(-ep/100); print('fase', ep, round(e,3), round(sg,3), round(H(1,sg),3), round(e*H(1,sg),3))
# RNT
hh=0; L=[]
for e in (1,0,0,0,0,0): hh=tanh(.5*e+.8*hh); L.append(round(hh,4))
print('eco', L)
h1=tanh(.5); h2=tanh(.25+.8*h1); h3=tanh(-.2+.8*h2); d3=2*(h3-.2)*(1-h3**2); d2=d3*.8*(1-h2**2)
print('bptt', [round(v,6) for v in (h1,h2,h3,(h3-.2)**2)], round(d3*h2,8), round(d2*h1,8), round(d3*h2+d2*h1,8), round(.8-.1*(d3*h2+d2*h1),6))
print('fatores bptt', round(2*(h3-.2),6), round(1-h3**2,6), round(1-h2**2,6))
for fz in (.5,.9,.99,1.01,1.1,1.5): print('fator', fz, ['%.3g'%fz**n for n in (5,25,50,100)])
print('tanh', [(v, round(tanh(v),4), round(1-tanh(v)**2,4)) for v in (0,.5,1,2,4)])
print('lstm', 4*50*52, 5000*51, 255000/10400, 25*51, 10400/11701, 4*100*102, 40800/10400, round(.72+.3,2), round(tanh(1.02),4), round(.7*tanh(1.02),4))
print('meia-vida', [(v, round(log(.5)/log(v),1), '%.2g'%v**100) for v in (.5,.8,.9,.95,.99,.999)])
