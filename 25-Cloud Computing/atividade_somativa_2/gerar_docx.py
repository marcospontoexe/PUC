# gerar_docx.py
# Converte o documento_justificativas.md num .docx do Word, com:
# índice clicável (links internos para marcadores nos títulos), tabelas com cabeçalho repetido,
# a imagem da arquitetura, listas com marcadores e numeradas, links externos e número de página.
# Uso: python gerar_docx.py <arquivo.md> <saida.docx>
import os
import re
import sys

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

md_path, out_path = sys.argv[1], sys.argv[2]
pasta_md = os.path.dirname(os.path.abspath(md_path))
linhas = open(md_path, encoding="utf-8").read().splitlines()

AZUL_ESCURO = RGBColor(0x1F, 0x38, 0x64)  # cor dos títulos
CINZA = RGBColor(0x59, 0x59, 0x59)        # cor de cabeçalho, rodapé e linhas "Fonte:"
LARGURA_CM = 16.0                         # largura útil: A4 (21 cm) menos 2,5 cm de cada margem
FONTE = "Calibri"
FONTE_CODIGO = "Consolas"

avisos = []  # problemas encontrados na conversão (link interno sem destino, por exemplo)


# --- Utilitários de formatação --------------------------------------------------------
def definir_fonte(rpr, nome):
    """Fixa a fonte em todos os alfabetos e remove a fonte do tema, que teria prioridade."""
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for atributo in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rfonts.get(qn(atributo)) is not None:
            del rfonts.attrib[qn(atributo)]
    for atributo in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(atributo), nome)


def slug_github(titulo):
    """Gera a âncora no padrão do GitHub: minúsculas, sem pontuação, espaços viram hífen."""
    s = titulo.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def adicionar_hyperlink(par, texto, url=None, ancora=None, negrito=False, tamanho=None):
    """Cria um link clicável: externo (url) ou interno, para um marcador do documento (ancora)."""
    h = OxmlElement("w:hyperlink")
    if url:
        h.set(qn("r:id"), par.part.relate_to(url, RT.HYPERLINK, is_external=True))
    else:
        h.set(qn("w:anchor"), ancora)
    h.set(qn("w:history"), "1")
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    if negrito:
        rpr.append(OxmlElement("w:b"))
    cor = OxmlElement("w:color")
    cor.set(qn("w:val"), "0563C1")
    rpr.append(cor)
    if tamanho:
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), str(int(tamanho * 2)))
        rpr.append(sz)
    sublinhado = OxmlElement("w:u")
    sublinhado.set(qn("w:val"), "single")
    rpr.append(sublinhado)
    r.append(rpr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = texto
    r.append(t)
    h.append(r)
    par._p.append(h)


def adicionar_trecho(par, texto, negrito=False, italico=False, codigo=False, tamanho=None, cor=None):
    """Acrescenta um pedaço de texto com a formatação pedida."""
    run = par.add_run(texto)
    run.bold = negrito or None
    run.italic = italico or None
    if codigo:
        definir_fonte(run._r.get_or_add_rPr(), FONTE_CODIGO)
        run.font.size = Pt((tamanho or 11) - 1)
    elif tamanho:
        run.font.size = Pt(tamanho)
    if cor is not None:
        run.font.color.rgb = cor
    return run


# Marcações em linha do markdown: **negrito**, `código`, [texto](link) e endereço solto
TOKEN = re.compile(r"\*\*(.+?)\*\*|`([^`]+)`|\[([^\]]+)\]\(([^)]+)\)|(https?://[^\s)]+)")


def adicionar_inline(par, texto, negrito=False, italico=False, tamanho=None, cor=None):
    """Converte o texto com marcações em linha para trechos formatados do Word."""
    pos = 0
    for m in TOKEN.finditer(texto):
        if m.start() > pos:
            adicionar_trecho(par, texto[pos:m.start()], negrito, italico, False, tamanho, cor)
        if m.group(1) is not None:      # **negrito** (pode conter `código`)
            adicionar_inline(par, m.group(1), True, italico, tamanho, cor)
        elif m.group(2) is not None:    # `código`
            adicionar_trecho(par, m.group(2), negrito, italico, True, tamanho, cor)
        elif m.group(3) is not None:    # [texto](link)
            destino = m.group(4)
            if destino.startswith("#"):
                marcador = marcadores.get(destino[1:])
                if marcador is None:
                    avisos.append("link interno sem destino: " + destino)
                    adicionar_trecho(par, m.group(3), negrito, italico, False, tamanho, cor)
                else:
                    adicionar_hyperlink(par, m.group(3), ancora=marcador, negrito=negrito, tamanho=tamanho)
            else:
                adicionar_hyperlink(par, m.group(3), url=destino, negrito=negrito, tamanho=tamanho)
        else:                           # endereço solto, como o link do vídeo
            adicionar_hyperlink(par, m.group(5), url=m.group(5), negrito=negrito, tamanho=tamanho)
        pos = m.end()
    if pos < len(texto):
        adicionar_trecho(par, texto[pos:], negrito, italico, False, tamanho, cor)


def adicionar_campo(par, instrucao, tamanho, cor):
    """Insere um campo do Word, como PAGE (página atual) ou NUMPAGES (total de páginas)."""
    def run_com(elemento):
        run = par.add_run()
        run.font.size = Pt(tamanho)
        run.font.color.rgb = cor
        run._r.append(elemento)
    inicio = OxmlElement("w:fldChar")
    inicio.set(qn("w:fldCharType"), "begin")
    run_com(inicio)
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " " + instrucao + " "
    run_com(instr)
    separa = OxmlElement("w:fldChar")
    separa.set(qn("w:fldCharType"), "separate")
    run_com(separa)
    adicionar_trecho(par, "1", tamanho=tamanho, cor=cor)
    fim = OxmlElement("w:fldChar")
    fim.set(qn("w:fldCharType"), "end")
    run_com(fim)


# --- Documento, página e estilos --------------------------------------------------------
doc = Document()
secao = doc.sections[0]
secao.page_width, secao.page_height = Cm(21), Cm(29.7)  # A4
for margem in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(secao, margem, Cm(2.5))

normal = doc.styles["Normal"]
definir_fonte(normal.element.get_or_add_rPr(), FONTE)
normal.font.size = Pt(11)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.15
# Idioma português do Brasil, para a revisão ortográfica do Word
rpr_normal = normal.element.get_or_add_rPr()
for antigo in rpr_normal.findall(qn("w:lang")):  # evita dois w:lang no mesmo estilo
    rpr_normal.remove(antigo)
idioma = OxmlElement("w:lang")
idioma.set(qn("w:val"), "pt-BR")
idioma.set(qn("w:eastAsia"), "pt-BR")
rpr_normal.append(idioma)

titulo_estilo = doc.styles["Title"]
definir_fonte(titulo_estilo.element.get_or_add_rPr(), FONTE)
titulo_estilo.font.size = Pt(20)
titulo_estilo.font.bold = True
titulo_estilo.font.color.rgb = AZUL_ESCURO
titulo_estilo.paragraph_format.space_before = Pt(0)
titulo_estilo.paragraph_format.space_after = Pt(12)

h1 = doc.styles["Heading 1"]
definir_fonte(h1.element.get_or_add_rPr(), FONTE)
h1.font.size = Pt(14)
h1.font.bold = True
h1.font.color.rgb = AZUL_ESCURO
h1.paragraph_format.space_before = Pt(18)
h1.paragraph_format.space_after = Pt(6)
h1.paragraph_format.keep_with_next = True

# Cabeçalho e rodapé com número de página
cab = secao.header.paragraphs[0]
cab.alignment = WD_ALIGN_PARAGRAPH.RIGHT
adicionar_trecho(cab, "Cloud Computing · Atividade Somativa 2", tamanho=9, cor=CINZA)
rod = secao.footer.paragraphs[0]
rod.alignment = WD_ALIGN_PARAGRAPH.CENTER
adicionar_trecho(rod, "Página ", tamanho=9, cor=CINZA)
adicionar_campo(rod, "PAGE", 9, CINZA)
adicionar_trecho(rod, " de ", tamanho=9, cor=CINZA)
adicionar_campo(rod, "NUMPAGES", 9, CINZA)


# --- Numeração das listas -------------------------------------------------------------------
numeracao = doc.part.numbering_part.element


def criar_abstrato(id_abs, niveis):
    """Cria uma definição de lista. niveis: lista de (formato, texto, recuo em twips)."""
    a = OxmlElement("w:abstractNum")
    a.set(qn("w:abstractNumId"), str(id_abs))
    for nivel, (formato, texto, recuo) in enumerate(niveis):
        lvl = OxmlElement("w:lvl")
        lvl.set(qn("w:ilvl"), str(nivel))
        for tag, valor in (("w:start", "1"), ("w:numFmt", formato), ("w:lvlText", texto), ("w:lvlJc", "left")):
            e = OxmlElement(tag)
            e.set(qn("w:val"), valor)
            lvl.append(e)
        ppr = OxmlElement("w:pPr")
        ind = OxmlElement("w:ind")
        ind.set(qn("w:left"), str(recuo))
        ind.set(qn("w:hanging"), "360")
        ppr.append(ind)
        lvl.append(ppr)
        if formato == "bullet":
            rpr = OxmlElement("w:rPr")
            definir_fonte(rpr, "Symbol" if texto == "" else "Courier New")
            lvl.append(rpr)
        a.append(lvl)
    # As definições (abstractNum) precisam vir antes das listas (num) no numbering.xml
    primeira_num = numeracao.find(qn("w:num"))
    if primeira_num is not None:
        primeira_num.addprevious(a)
    else:
        numeracao.append(a)


def criar_lista(id_abs, reiniciar=False):
    """Cria uma lista (num) ligada a uma definição. Cada lista numerada nova recomeça do 1."""
    novo_id = max([int(n.get(qn("w:numId"))) for n in numeracao.findall(qn("w:num"))] + [0]) + 1
    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(novo_id))
    abs_id = OxmlElement("w:abstractNumId")
    abs_id.set(qn("w:val"), str(id_abs))
    num.append(abs_id)
    if reiniciar:
        sobre = OxmlElement("w:lvlOverride")
        sobre.set(qn("w:ilvl"), "0")
        inicio = OxmlElement("w:startOverride")
        inicio.set(qn("w:val"), "1")
        sobre.append(inicio)
        num.append(sobre)
    numeracao.append(num)
    return novo_id


ABS_MARCADOR, ABS_NUMERO = 900, 901
criar_abstrato(ABS_MARCADOR, [("bullet", "", 360), ("bullet", "o", 720)])
criar_abstrato(ABS_NUMERO, [("decimal", "%1.", 360)])
LISTA_MARCADORES = criar_lista(ABS_MARCADOR)


def aplicar_lista(par, num_id, nivel):
    """Liga o parágrafo a uma lista, no nível pedido (0 = primeiro nível)."""
    ppr = par._p.get_or_add_pPr()
    numpr = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), str(nivel))
    nid = OxmlElement("w:numId")
    nid.set(qn("w:val"), str(num_id))
    numpr.append(ilvl)
    numpr.append(nid)
    ppr.append(numpr)
    par.paragraph_format.space_after = Pt(3)


# --- Tabelas ---------------------------------------------------------------------------------
# Peso de cada coluna, escolhido pelo primeiro título da tabela (o resto divide por igual)
PESOS = {
    "Situação": [4, 2, 2],
    "Pergunta da Unidade 3": [1, 2],
    "Componente": [2.2, 2.6, 5],
    "Alerta": [1.6, 2.7, 4, 1.7, 1.4],
    "Recurso criado": [3, 4.4, 3.6],
}


def definir_largura(elemento_pr, tag, twips):
    w = elemento_pr.find(qn(tag))
    if w is None:
        w = OxmlElement(tag)
        elemento_pr.append(w)
    w.set(qn("w:w"), str(twips))
    w.set(qn("w:type"), "dxa")


def adicionar_tabela(linhas_tabela):
    celulas = [[c.strip() for c in l.strip().strip("|").split("|")] for l in linhas_tabela]
    cabecalho, corpo = celulas[0], celulas[2:]  # a linha 2 é o separador |---|
    n = len(cabecalho)
    pesos = PESOS.get(cabecalho[0], [1] * n)
    larguras = [LARGURA_CM * p / sum(pesos) for p in pesos]
    twips = [int(round(l / 2.54 * 1440)) for l in larguras]

    tabela = doc.add_table(rows=1 + len(corpo), cols=n)
    tabela.style = "Table Grid"
    tabela.alignment = WD_TABLE_ALIGNMENT.CENTER
    tabela.autofit = False  # o python-docx grava aqui o layout fixo (w:tblLayout) na ordem certa
    definir_largura(tabela._tbl.tblPr, "w:tblW", sum(twips))
    for i, col in enumerate(tabela._tbl.tblGrid.findall(qn("w:gridCol"))):
        col.set(qn("w:w"), str(twips[i]))

    for i, linha in enumerate([cabecalho] + corpo):
        row = tabela.rows[i]
        trpr = row._tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:cantSplit"))      # a linha não se parte entre páginas
        if i == 0:
            trpr.append(OxmlElement("w:tblHeader"))  # o cabeçalho se repete em cada página
        for j in range(n):
            cel = row.cells[j]
            tcpr = cel._tc.get_or_add_tcPr()
            definir_largura(tcpr, "w:tcW", twips[j])
            if i == 0:
                sombra = OxmlElement("w:shd")
                sombra.set(qn("w:val"), "clear")
                sombra.set(qn("w:color"), "auto")
                sombra.set(qn("w:fill"), "D9E2F3")
                tcpr.append(sombra)
            par = cel.paragraphs[0]
            par.paragraph_format.space_after = Pt(2)
            par.paragraph_format.line_spacing = 1.0
            if i == 0:
                # Prende o cabeçalho à primeira linha: ele não fica sozinho no pé da página
                par.paragraph_format.keep_with_next = True
            texto = linha[j] if j < len(linha) else ""
            adicionar_inline(par, texto, negrito=(i == 0), tamanho=9.5)
    # Espaço depois da tabela
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


# --- Pré-leitura: um marcador para cada título "## ", na âncora do GitHub ---------------------
marcadores = {}
for linha in linhas:
    if linha.startswith("## "):
        marcadores[slug_github(linha[3:])] = "sec%d" % (len(marcadores) + 1)
id_marcador = 0

def proxima_e_fonte(indice):
    """Diz se a próxima linha com texto é uma linha "Fonte:", que deve ficar junto do parágrafo."""
    for seguinte in linhas[indice + 1:]:
        if seguinte.strip():
            return seguinte.strip().startswith("Fonte")
    return False


# O modelo do python-docx traz <w:zoom> sem o atributo obrigatório "percent"
zoom = doc.settings.element.find(qn("w:zoom"))
if zoom is not None and zoom.get(qn("w:percent")) is None:
    zoom.set(qn("w:percent"), "100")

# --- Conversão linha a linha -------------------------------------------------------------------------
i = 0
lista_numerada = None   # id da lista numerada em andamento
figuras = 0
while i < len(linhas):
    linha = linhas[i]
    texto = linha.strip()

    if not texto:
        i += 1
        continue

    if texto.startswith("|"):  # tabela: junta as linhas seguidas que começam com |
        bloco = []
        while i < len(linhas) and linhas[i].strip().startswith("|"):
            bloco.append(linhas[i])
            i += 1
        adicionar_tabela(bloco)
        lista_numerada = None
        continue

    m_num = re.match(r"^(\d+)\. (.*)$", texto)
    if not m_num:
        lista_numerada = None

    if texto.startswith("# "):
        par = doc.add_paragraph(style="Title")
        adicionar_inline(par, texto[2:])
        doc.core_properties.title = texto[2:]
    elif texto.startswith("## "):
        par = doc.add_paragraph(style="Heading 1")
        adicionar_inline(par, texto[3:])
        # Marcador no título, destino dos links do índice
        nome = marcadores[slug_github(texto[3:])]
        id_marcador += 1
        inicio = OxmlElement("w:bookmarkStart")
        inicio.set(qn("w:id"), str(id_marcador))
        inicio.set(qn("w:name"), nome)
        fim = OxmlElement("w:bookmarkEnd")
        fim.set(qn("w:id"), str(id_marcador))
        primeiro_run = par._p.find(qn("w:r"))
        primeiro_run.addprevious(inicio)
        par._p.append(fim)
    elif texto.startswith("!["):  # imagem: ![texto alternativo](arquivo)
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", texto)
        par = doc.add_paragraph()
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.paragraph_format.keep_with_next = True
        par.add_run().add_picture(os.path.join(pasta_md, m.group(2)), width=Cm(LARGURA_CM))
        figuras += 1
        legenda = doc.add_paragraph()
        legenda.alignment = WD_ALIGN_PARAGRAPH.CENTER
        adicionar_trecho(legenda, "Figura %d: %s" % (figuras, m.group(1)), italico=True, tamanho=9.5, cor=CINZA)
    elif re.match(r"^\s*- ", linha):  # lista com marcadores (2 espaços = um nível a mais)
        nivel = (len(linha) - len(linha.lstrip(" "))) // 2
        par = doc.add_paragraph()
        aplicar_lista(par, LISTA_MARCADORES, nivel)
        adicionar_inline(par, texto[2:])
    elif m_num:  # lista numerada: cada lista nova recomeça do 1
        if lista_numerada is None:
            lista_numerada = criar_lista(ABS_NUMERO, reiniciar=True)
        par = doc.add_paragraph()
        aplicar_lista(par, lista_numerada, 0)
        adicionar_inline(par, m_num.group(2))
    elif texto.startswith("Fonte"):  # linha de referência de uma tabela ou dos dados
        par = doc.add_paragraph()
        adicionar_inline(par, texto, italico=True, tamanho=9.5, cor=CINZA)
    else:
        par = doc.add_paragraph()
        adicionar_inline(par, texto)
        if texto.endswith(":"):  # frase que apresenta a tabela ou a lista seguinte
            par.paragraph_format.keep_with_next = True
    if proxima_e_fonte(i) and not texto.startswith("Fonte"):
        par.paragraph_format.keep_with_next = True
    i += 1

# Propriedades do arquivo, sem o nome da biblioteca como autor
doc.core_properties.author = ""
doc.core_properties.last_modified_by = ""
doc.core_properties.subject = "Cloud Computing (PUCPR)"
doc.core_properties.language = "pt-BR"

doc.save(out_path)
print("salvo:", out_path)
print("marcadores:", len(marcadores), "| figuras:", figuras)
print("avisos:", avisos if avisos else "nenhum")
