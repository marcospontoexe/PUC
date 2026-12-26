# Checagem estrutural do documento: cercas, tabelas, índice, links, imagens, clichês, emojis e travessões.
import os, re, sys

arq, pasta = sys.argv[1:3]
bruto = open(arq, 'rb').read()
print('CRLF', bruto.count(b'\r\n'), 'LF soltos', bruto.count(b'\n') - bruto.count(b'\r\n'), 'BOM', bruto[:3] == b'\xef\xbb\xbf')
t = bruto.decode('utf-8').replace('\r\n', '\n')
L = t.split('\n')

# separa linhas de código das de texto
dentro, fora, cercas = False, [], 0
for i, l in enumerate(L, 1):
    if l.startswith('```'):
        cercas += 1; dentro = not dentro; continue
    if not dentro:
        fora.append((i, l))
print('cercas', cercas, 'par' if cercas % 2 == 0 else 'IMPAR')

# colunas das tabelas (ignora \| e | dentro de código)
def cols(l):
    l = re.sub(r'`[^`]*`', 'x', l).replace('\\|', 'x').strip()
    return l.strip('|').count('|') + 1 if l.startswith('|') else 0
ant, ref, tabs = 0, 0, 0
for k, (i, l) in enumerate(fora):
    c = 0
    if l.startswith('|'):
        s = re.sub(r'`[^`]*`', 'x', l).replace('\\|', 'x').rstrip()
        if not s.endswith('|'): print('tabela sem | final', i)
        c = s.count('|') - 1
        if ant == 0:
            ref = c; tabs += 1
            if not re.match(r'^\|[-:| ]+\|$', fora[k + 1][1]): print('tabela sem separador', i)
            if fora[k - 1][1].strip(): print('tabela colada no texto', i)
        elif c != ref: print('colunas', i, c, '!=', ref)
    ant = c
print('tabelas', tabs)

# âncoras pela regra do GitHub
def anc(h):
    h = re.sub(r'[*`]', '', h).strip().lower()
    return re.sub(r'[^\w\- ]', '', h).replace(' ', '-')
usadas, anchors, tit = {}, set(), []
for i, l in fora:
    m = re.match(r'^(#{1,6}) (.+)$', l)
    if m:
        a = anc(m[2]); n = usadas.get(a, 0); usadas[a] = n + 1
        a2 = a if n == 0 else f'{a}-{n}'
        anchors.add(a2); tit.append((len(m[1]), m[2], a2, i))
links = [(i, x) for i, l in fora for x in re.findall(r'\]\(#([^)]+)\)', l)]
print('titulos', len(tit), 'h1', sum(1 for x in tit if x[0] == 1), 'links internos', len(links),
      'quebrados', [x for x in links if x[1] not in anchors])
# salto de nível
for a, b in zip(tit, tit[1:]):
    if b[0] > a[0] + 1: print('salto de nivel', b)

# índice × títulos h2/h3, na ordem
ini = next(i for i, l in enumerate(L) if l == '## Índice')
idx = [re.match(r'^( *)- \[(.+)\]\(#(.+)\)$', l).groups() for l in L[ini + 1:ini + 140] if re.match(r'^ *- \[.+\]\(#', l)]
esp = [('' if n == 2 else '  ', h, a) for n, h, a, _ in tit if n in (2, 3) and h != 'Índice']
print('indice', len(idx), 'esperado', len(esp), 'igual', idx == esp)

# seções citadas em texto existem?
nums = {m[0] for _, h, _, _ in tit for m in [re.match(r'\d+(\.\d+)+', h)] if m}
cit = {(i, x) for i, l in enumerate(L, 1) for x in re.findall(r'se(?:ção|ções) (\d+(?:\.\d+)+)', l)}
print('citacoes', len(cit), 'inexistentes', [c for c in cit if c[1] not in nums])

# imagens
for img in re.findall(r'!\[[^\]]*\]\(([^)]+)\)', t):
    print('img', img, os.path.exists(os.path.join(pasta, img)))

# sinais objetivos e arquivos de apoio
ruins = r'vale ressaltar|vale notar|vale lembrar|é importante (?:destacar|notar)|em resumo|em suma|ademais|nesse sentido|cenário atual|mergulh|desvend|jornada|robust|poderos|perfeit|sem complica|não apenas|não só|crucial|potencializ|alavanc|revolucion|DOCS|CLAUDE|CONTEXTO|AGENTS|\.claude|\.cursor|RNC/|S5_RNC|base_veiculos|⭐'
for i, l in enumerate(L, 1):
    m = re.search(ruins, l, re.I)
    if m: print('sinal', i, repr(m[0]), l[:100])
emo = [(i, c) for i, l in enumerate(L, 1) for c in l if ord(c) >= 0x1F000 or 0x2600 <= ord(c) <= 0x27BF]
print('emojis/simbolos', emo)
print('travessoes em texto', [i for i, l in fora if '—' in l], 'negritos', len(re.findall(r'\*\*[^*]+\*\*', t)))
print('linhas de texto > 122', [(i, len(l)) for i, l in fora if len(l) > 122 and not l.startswith('|') and not re.match(r'^\s*(-|\d+\.) ', l)])
