# -*- coding: utf-8 -*-
"""
Gera o Trabalho Final em Word (.docx), no padrão ABNT:
capa, folha de rosto, resumo, abstract, sumário (campo automático do Word),
seções numeradas, referências e numeração de página no conteúdo.

Observação: ao abrir no Word, atualize o sumário (clique nele e tecle F9 ->
"Atualizar o índice inteiro"), pois é um campo dinâmico.
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import conteudo_trabalho as C

TIMES = "Times New Roman"
MONO = "Consolas"


# --------------------------------------------------------------------------- #
def add_field(paragraph, instr, size=10, bold=False):
    run = paragraph.add_run()
    r = run._r
    for tp in ("begin",):
        fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), tp); r.append(fc)
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = instr; r.append(it)
    fc2 = OxmlElement("w:fldChar"); fc2.set(qn("w:fldCharType"), "separate"); r.append(fc2)
    t = OxmlElement("w:t"); t.text = "1"; r.append(t)
    fc3 = OxmlElement("w:fldChar"); fc3.set(qn("w:fldCharType"), "end"); r.append(fc3)
    run.font.name = TIMES; run.font.size = Pt(size); run.font.bold = bold


def set_pg_start(section, start):
    sectPr = section._sectPr
    pg = sectPr.find(qn("w:pgNumType"))
    if pg is None:
        pg = OxmlElement("w:pgNumType"); sectPr.append(pg)
    pg.set(qn("w:start"), str(start))


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def set_margins(section):
    section.top_margin = Cm(3); section.bottom_margin = Cm(2)
    section.left_margin = Cm(3); section.right_margin = Cm(2)


def corpo(doc, texto, indent=True):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = par.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(0); pf.space_before = Pt(0)
    if indent:
        pf.first_line_indent = Cm(1.25)
    _rich(par, texto)
    return par


def _rich(par, texto):
    """Interpreta <b>..</b> e <i>..</i> simples do conteúdo compartilhado."""
    import re
    tokens = re.split(r"(<b>|</b>|<i>|</i>)", texto)
    bold = ital = False
    for tk in tokens:
        if tk == "<b>": bold = True
        elif tk == "</b>": bold = False
        elif tk == "<i>": ital = True
        elif tk == "</i>": ital = False
        elif tk:
            run = par.add_run(tk.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&"))
            run.font.name = TIMES; run.font.size = Pt(12)
            run.font.bold = bold; run.font.italic = ital


def centro(doc, texto, bold=True, size=12, space=0):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_after = Pt(space)
    run = par.add_run(texto)
    run.font.name = TIMES; run.font.size = Pt(size); run.font.bold = bold
    return par


def branco(doc, n=1):
    for _ in range(n):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)


def caption(doc, texto):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_after = Pt(2)
    run = par.add_run(texto)
    run.font.name = TIMES; run.font.size = Pt(10)


def fonte_cap(doc):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_after = Pt(8)
    run = par.add_run("Fonte: elaborado pelo autor (2026).")
    run.font.name = TIMES; run.font.size = Pt(9)


def tabela(doc, titulo, dados):
    caption(doc, titulo)
    t = doc.add_table(rows=len(dados), cols=len(dados[0]))
    t.style = "Table Grid"
    t.alignment = 1  # center
    for i, linha in enumerate(dados):
        for j, val in enumerate(linha):
            cell = t.rows[i].cells[j]
            cell.paragraphs[0].paragraph_format.space_after = Pt(0)
            run = cell.paragraphs[0].add_run(str(val))
            run.font.name = TIMES; run.font.size = Pt(10); run.font.bold = (i == 0)
            if i == 0:
                shade(cell, "ECECEC")
    fonte_cap(doc)


def codigo(doc, titulo, linhas):
    caption(doc, titulo)
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    cell = t.rows[0].cells[0]
    shade(cell, "F5F5F5")
    cell.paragraphs[0].paragraph_format.space_after = Pt(0)
    first = True
    for ln in linhas:
        par = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        par.paragraph_format.space_after = Pt(0)
        run = par.add_run(ln if ln else " ")
        run.font.name = MONO; run.font.size = Pt(9)
    fonte_cap(doc)


def heading(doc, texto, nivel):
    h = doc.add_heading(level=nivel)
    h.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = h.add_run(texto)
    run.font.name = TIMES; run.font.size = Pt(12); run.font.bold = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return h


def titulo_pretextual(doc, texto):
    par = doc.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_after = Pt(12)
    run = par.add_run(texto)
    run.font.name = TIMES; run.font.size = Pt(12); run.font.bold = True


# --------------------------------------------------------------------------- #
def build():
    doc = Document()

    # estilo padrão
    normal = doc.styles["Normal"]
    normal.font.name = TIMES; normal.font.size = Pt(12)

    # estilos de heading em preto/Times
    for lvl in (1, 2):
        st = doc.styles[f"Heading {lvl}"]
        st.font.name = TIMES; st.font.size = Pt(12); st.font.bold = True
        st.font.color.rgb = RGBColor(0, 0, 0)

    sec1 = doc.sections[0]
    set_margins(sec1)
    sec1.different_first_page_header_footer = True
    set_pg_start(sec1, 0)  # capa = 0 (nao contada); numeros aparecem so no conteudo

    # ---- CAPA ----
    branco(doc, 1)
    centro(doc, C.INSTITUICAO)
    centro(doc, C.CURSO)
    branco(doc, 10)
    centro(doc, C.AUTOR)
    branco(doc, 7)
    centro(doc, C.TITULO, size=16)
    centro(doc, C.SUBTITULO, bold=False, size=13)
    branco(doc, 11)
    centro(doc, C.CIDADE)
    centro(doc, C.ANO)
    doc.add_page_break()

    # ---- FOLHA DE ROSTO ----
    branco(doc, 1)
    centro(doc, C.AUTOR)
    branco(doc, 10)
    centro(doc, C.TITULO, size=16)
    centro(doc, C.SUBTITULO, bold=False, size=13)
    branco(doc, 2)
    # natureza recuada à direita
    nat = doc.add_paragraph()
    nat.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    nat.paragraph_format.left_indent = Cm(7)
    nat.paragraph_format.line_spacing = 1.0
    r = nat.add_run(C.NATUREZA); r.font.name = TIMES; r.font.size = Pt(11)
    branco(doc, 9)
    centro(doc, C.CIDADE)
    centro(doc, C.ANO)
    doc.add_page_break()

    # ---- RESUMO ----
    titulo_pretextual(doc, "RESUMO")
    corpo(doc, C.RESUMO, indent=False)
    pk = doc.add_paragraph(); pk.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pk.paragraph_format.space_before = Pt(12)
    rb = pk.add_run("Palavras-chave: "); rb.font.name = TIMES; rb.font.size = Pt(12); rb.font.bold = True
    rk = pk.add_run(C.PALAVRAS_CHAVE); rk.font.name = TIMES; rk.font.size = Pt(12)
    doc.add_page_break()

    # ---- ABSTRACT ----
    titulo_pretextual(doc, "ABSTRACT")
    corpo(doc, C.ABSTRACT, indent=False)
    pk = doc.add_paragraph(); pk.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pk.paragraph_format.space_before = Pt(12)
    rb = pk.add_run("Keywords: "); rb.font.name = TIMES; rb.font.size = Pt(12); rb.font.bold = True; rb.font.italic = True
    rk = pk.add_run(C.KEYWORDS); rk.font.name = TIMES; rk.font.size = Pt(12); rk.font.italic = True
    doc.add_page_break()

    # ---- SUMÁRIO (campo TOC) ----
    titulo_pretextual(doc, "SUMÁRIO")
    toc_par = doc.add_paragraph()
    add_field(toc_par, 'TOC \\o "1-2" \\h \\z \\u', size=12)

    # ---- SEÇÃO 2: conteúdo textual (com numeração de página) ----
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    set_margins(sec2)
    sec2.different_first_page_header_footer = False
    sec2.header.is_linked_to_previous = False
    hp = sec2.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_field(hp, "PAGE", size=10)

    for tipo, num, titulo, paras in C.ESTRUTURA:
        heading(doc, f"{num} {titulo}", 1 if tipo == "SEC" else 2)
        for par in paras:
            if par in C.TABELAS:
                kind, cap, dados = C.TABELAS[par]
                if kind == "tabela":
                    tabela(doc, cap, dados)
                else:
                    codigo(doc, cap, dados)
            else:
                corpo(doc, par)

    # ---- REFERÊNCIAS ----
    doc.add_page_break()
    titulo_pretextual(doc, "REFERÊNCIAS")
    for ref in sorted(C.REFERENCIAS):
        par = doc.add_paragraph()
        par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        par.paragraph_format.space_after = Pt(12)
        par.paragraph_format.line_spacing = 1.0
        _rich(par, ref)

    doc.save("Trabalho_Final_Sistema_Academico_Distribuido.docx")
    print("DOCX ABNT gerado com sucesso.")


if __name__ == "__main__":
    build()
