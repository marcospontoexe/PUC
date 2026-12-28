# Confere se cada citação entre aspas do Resumo existe no texto dos 8 PDFs (ignora quebra de linha, acento e caixa).
# Uso, no Git Bash e na raiz do projeto (precisa do pdftotext, que já vem com ele): python citacoes.py Resumo.md .
# "--" não é erro por si só: aspas também aparecem em exemplos do próprio Resumo. Olhar só o que é atribuído ao material.
import glob, re, subprocess, sys, unicodedata

def limpa(t):
    t = unicodedata.normalize('NFKD', t)
    t = ''.join(c for c in t if not unicodedata.combining(c)).lower()
    return re.sub(r'[^a-z0-9]+', ' ', t).strip()

pdfs = {}
for p in sorted(glob.glob(sys.argv[2] + '/[1-8]-*.pdf')):
    saida = subprocess.run(['pdftotext', '-enc', 'UTF-8', '-layout', p, '-'], capture_output=True, check=True).stdout
    pdfs[re.search(r'(\d)-[^/\\]*$', p).group(1)] = limpa(saida.decode('utf-8', 'ignore'))
t = open(sys.argv[1], encoding='utf-8').read()
# apaga os blocos de código e as marcas de citação, mantendo a contagem de linhas
t = re.sub(r'```.*?```', lambda m: '\n' * m.group().count('\n'), t, flags=re.S).replace('\n> ', '\n')
for m in re.finditer(r'"([^"\n]*(?:\n[^"\n]+){0,5})"', t):
    if len(m.group(1)) >= 12:
        onde = [n for n, x in pdfs.items() if limpa(m.group(1)) in x]
        print('PDF ' + ','.join(onde) if onde else '--', '| linha', t[:m.start()].count('\n') + 1, '|', m.group(1).replace('\n', ' ')[:110])
