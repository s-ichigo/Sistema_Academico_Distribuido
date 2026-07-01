# -*- coding: utf-8 -*-
"""
Gera o Trabalho Final em PDF, no padrão ABNT:
capa, folha de rosto, resumo, abstract, sumário paginado, seções numeradas,
referências e numeração de página (exibida a partir da Introdução).
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, black
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether
)
from reportlab.platypus.tableofcontents import TableOfContents

import conteudo_trabalho as C

# --------------------------------------------------------------------------- #
PRETO = black
CINZA_BORDA = HexColor("#666666")
CINZA_FUNDO = HexColor("#ECECEC")

ss = getSampleStyleSheet()

TITULO_CAPA = ParagraphStyle("TITULO_CAPA", parent=ss["Normal"], fontName="Times-Bold",
                             fontSize=16, alignment=TA_CENTER, leading=20)
SUBT_CAPA = ParagraphStyle("SUBT_CAPA", parent=ss["Normal"], fontName="Times-Roman",
                           fontSize=13, alignment=TA_CENTER, leading=18)
CENTRO = ParagraphStyle("CENTRO", parent=ss["Normal"], fontName="Times-Roman",
                        fontSize=12, alignment=TA_CENTER, leading=16)
CENTRO_B = ParagraphStyle("CENTRO_B", parent=CENTRO, fontName="Times-Bold")
NATUREZA = ParagraphStyle("NATUREZA", parent=ss["Normal"], fontName="Times-Roman",
                          fontSize=11, alignment=TA_JUSTIFY, leading=15,
                          leftIndent=7 * cm)
SEC = ParagraphStyle("SEC", parent=ss["Normal"], fontName="Times-Bold", fontSize=12,
                     textColor=PRETO, spaceBefore=14, spaceAfter=8, leading=16,
                     keepWithNext=1)
SUB = ParagraphStyle("SUBSEC", parent=ss["Normal"], fontName="Times-Bold", fontSize=12,
                     textColor=PRETO, spaceBefore=10, spaceAfter=6, leading=16,
                     keepWithNext=1)
CORPO = ParagraphStyle("CORPO", parent=ss["Normal"], fontName="Times-Roman", fontSize=12,
                       alignment=TA_JUSTIFY, leading=18, firstLineIndent=1.25 * cm,
                       spaceAfter=0)
CORPO_SEM = ParagraphStyle("CORPO_SEM", parent=CORPO, firstLineIndent=0)
RESUMO_TIT = ParagraphStyle("RESUMO_TIT", parent=SEC, alignment=TA_CENTER, spaceAfter=10)
CHAVE = ParagraphStyle("CHAVE", parent=CORPO_SEM, spaceBefore=10)
CODE = ParagraphStyle("CODE", parent=ss["Normal"], fontName="Courier", fontSize=8.6,
                      textColor=HexColor("#111111"), leading=11)
CAPTION = ParagraphStyle("CAPTION", parent=ss["Normal"], fontName="Times-Roman",
                         fontSize=10, alignment=TA_CENTER, leading=13, spaceBefore=3)
FONTE_CAP = ParagraphStyle("FONTE_CAP", parent=CAPTION, fontSize=9, spaceBefore=1, spaceAfter=8)
CELL = ParagraphStyle("CELL", parent=ss["Normal"], fontName="Times-Roman", fontSize=10, leading=12)
CELL_B = ParagraphStyle("CELL_B", parent=CELL, fontName="Times-Bold")


def p(txt, style=CORPO):
    return Paragraph(txt, style)


def tabela(titulo, dados):
    linhas = [[Paragraph(str(c), CELL_B if i == 0 else CELL) for c in linha]
              for i, linha in enumerate(dados)]
    ncols = len(dados[0])
    total = 165 * mm
    if ncols == 2:
        larg = [total * 0.42, total * 0.58]
    elif ncols == 4 and titulo.startswith("Quadro 2"):
        larg = [26 * mm, 15 * mm, 84 * mm, 40 * mm]
    elif ncols == 4:
        larg = [26 * mm, 40 * mm, 52 * mm, 47 * mm]
    else:
        larg = [total / ncols] * ncols
    t = Table(linhas, colWidths=larg, hAlign="CENTER")
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.6, CINZA_BORDA),
        ("BACKGROUND", (0, 0), (-1, 0), CINZA_FUNDO),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return KeepTogether([Paragraph(titulo, CAPTION), t,
                         Paragraph("Fonte: elaborado pelo autor (2026).", FONTE_CAP)])


def codigo(titulo, linhas):
    flows = [Paragraph(titulo, CAPTION)]
    corpo = []
    for ln in linhas:
        safe = ln.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        corpo.append(Paragraph(safe or "&nbsp;", CODE))
    box = Table([[c] for c in corpo], colWidths=[165 * mm])
    box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HexColor("#F5F5F5")),
        ("BOX", (0, 0), (-1, -1), 0.5, CINZA_BORDA),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))
    flows.append(box)
    flows.append(Paragraph("Fonte: elaborado pelo autor (2026).", FONTE_CAP))
    return KeepTogether(flows)


# --------------------------------------------------------------------------- #
class ABNTDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        super().__init__(filename, **kw)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="normal")
        self.addPageTemplates([PageTemplate(id="corpo", frames=[frame], onPage=self._numero)])
        self.intro_page = None

    def _numero(self, canvas, doc):
        pn = canvas.getPageNumber()
        if self.intro_page and pn >= self.intro_page:
            canvas.setFont("Times-Roman", 10)
            # capa nao e contada -> numero exibido = pagina fisica - 1
            canvas.drawRightString(A4[0] - 2 * cm, A4[1] - 1.5 * cm, str(pn - 1))

    def afterFlowable(self, flowable):
        if not isinstance(flowable, Paragraph):
            return
        nome = flowable.style.name
        if nome in ("SEC", "SUBSEC"):
            texto = flowable.getPlainText()
            nivel = 0 if nome == "SEC" else 1
            self.notify("TOCEntry", (nivel, texto, self.page - 1))
            if texto.strip().upper().startswith("1 INTRODU") and self.intro_page is None:
                self.intro_page = self.page


# --------------------------------------------------------------------------- #
def montar():
    story = []

    # ---- CAPA ----
    story.append(Spacer(1, 0.4 * cm))
    story.append(p(C.INSTITUICAO, CENTRO_B))
    story.append(p(C.CURSO, CENTRO_B))
    story.append(Spacer(1, 5.5 * cm))
    story.append(p(C.AUTOR, CENTRO_B))
    story.append(Spacer(1, 3.5 * cm))
    story.append(p(C.TITULO, TITULO_CAPA))
    story.append(p(C.SUBTITULO, SUBT_CAPA))
    story.append(Spacer(1, 6.0 * cm))
    story.append(p(C.CIDADE, CENTRO_B))
    story.append(p(C.ANO, CENTRO_B))
    story.append(PageBreak())

    # ---- FOLHA DE ROSTO ----
    story.append(Spacer(1, 0.4 * cm))
    story.append(p(C.AUTOR, CENTRO_B))
    story.append(Spacer(1, 5.5 * cm))
    story.append(p(C.TITULO, TITULO_CAPA))
    story.append(p(C.SUBTITULO, SUBT_CAPA))
    story.append(Spacer(1, 1.5 * cm))
    story.append(p(C.NATUREZA, NATUREZA))
    story.append(Spacer(1, 5.0 * cm))
    story.append(p(C.CIDADE, CENTRO_B))
    story.append(p(C.ANO, CENTRO_B))
    story.append(PageBreak())

    # ---- RESUMO ----
    story.append(p("RESUMO", RESUMO_TIT))
    story.append(p(C.RESUMO, CORPO_SEM))
    story.append(p("<b>Palavras-chave:</b> " + C.PALAVRAS_CHAVE, CHAVE))
    story.append(PageBreak())

    # ---- ABSTRACT ----
    story.append(p("ABSTRACT", RESUMO_TIT))
    story.append(p(C.ABSTRACT, CORPO_SEM))
    story.append(p("<b>Keywords:</b> " + C.KEYWORDS, CHAVE))
    story.append(PageBreak())

    # ---- SUMÁRIO ----
    story.append(p("SUMÁRIO", RESUMO_TIT))
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle("TOC0", fontName="Times-Bold", fontSize=12, leading=20,
                       leftIndent=0, firstLineIndent=0),
        ParagraphStyle("TOC1", fontName="Times-Roman", fontSize=12, leading=18,
                       leftIndent=14, firstLineIndent=0),
    ]
    story.append(toc)
    story.append(PageBreak())

    # ---- SEÇÕES TEXTUAIS ----
    for tipo, num, titulo, paras in C.ESTRUTURA:
        estilo = SEC if tipo == "SEC" else SUB
        story.append(Paragraph(f"{num} {titulo}", estilo))
        for par in paras:
            if par in C.TABELAS:
                kind, cap, dados = C.TABELAS[par]
                story.append(Spacer(1, 4))
                story.append(tabela(cap, dados) if kind == "tabela" else codigo(cap, dados))
                story.append(Spacer(1, 4))
            else:
                story.append(p(par, CORPO))

    # ---- REFERÊNCIAS ----
    story.append(PageBreak())
    story.append(Paragraph("REFERÊNCIAS", RESUMO_TIT))
    ref_style = ParagraphStyle("REF", parent=ss["Normal"], fontName="Times-Roman",
                               fontSize=12, alignment=TA_JUSTIFY, leading=18, spaceAfter=10)
    for r in sorted(C.REFERENCIAS):
        story.append(Paragraph(r, ref_style))

    return story


def build():
    doc = ABNTDoc(
        "Trabalho_Final_Sistema_Academico_Distribuido.pdf",
        pagesize=A4,
        leftMargin=3 * cm, rightMargin=2 * cm,
        topMargin=3 * cm, bottomMargin=2 * cm,
        title="Sistema Academico Distribuido - Trabalho Final",
        author="Autor",
    )
    story = montar()
    doc.multiBuild(story)
    print("PDF ABNT gerado:", doc.intro_page, "(pagina fisica da Introducao)")


if __name__ == "__main__":
    build()
