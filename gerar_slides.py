"""
Slide deck (PowerPoint 16:9) — Sistema Academico Distribuido.
Mesmo conteudo da versao anterior, com visual refeito para seguir o modelo
"pitch deck" (off-white + preto pesado + laranja, cantos chanfrados, setas
diagonais e paineis "ranhurados" no lugar de fotos).
"""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ----------------------------------------------------------------------------- #
# Paleta
BG        = RGBColor(0xF1, 0xF0, 0xEC)   # off-white
INK       = RGBColor(0x17, 0x18, 0x1A)   # quase preto
PANEL     = RGBColor(0x1E, 0x1E, 0x20)   # painel escuro
STRIPE    = RGBColor(0x34, 0x35, 0x3A)   # ranhura clara do painel
ORANGE    = RGBColor(0xE8, 0x53, 0x1F)   # laranja de destaque
ORANGE_DK = RGBColor(0xC2, 0x42, 0x16)
GRAYCHIP  = RGBColor(0xCD, 0xD3, 0xD0)   # cinza dos chips
GRAYTX    = RGBColor(0x6E, 0x6E, 0x6E)   # texto secundario
INKSOFT   = RGBColor(0x3A, 0x3B, 0x3E)
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
LINE      = RGBColor(0xCB, 0xC9, 0xC2)

# Tipografia (fontes presentes no Windows 11)
HEAVY = "Segoe UI Black"
SEMI  = "Segoe UI Semibold"
REG   = "Segoe UI"
MONO  = "Consolas"

# Cabecalho superior de cada slide (estilo do modelo). Coloque False para
# remover o cabecalho corrido de todos os slides de uma vez.
MOSTRAR_CABECALHO = False

W = Inches(13.333)
H = Inches(7.5)

prs = Presentation()
prs.slide_width = W
prs.slide_height = H
BLANK = prs.slide_layouts[6]


# ----------------------------------------------------------------------------- #
# Helpers
def novo_slide(cor=BG):
    s = prs.slides.add_slide(BLANK)
    f = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H)
    f.fill.solid(); f.fill.fore_color.rgb = cor
    f.line.fill.background(); f.shadow.inherit = False
    return s


def rect(s, x, y, w, h, cor, forma=MSO_SHAPE.RECTANGLE, linha=None, lw=1.0):
    shp = s.shapes.add_shape(forma, int(x), int(y), int(w), int(h))
    if cor is None:
        shp.fill.background()
    else:
        shp.fill.solid(); shp.fill.fore_color.rgb = cor
    if linha is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = linha; shp.line.width = Pt(lw)
    shp.shadow.inherit = False
    return shp


def snip(s, x, y, w, h, cor, corte=0.16, linha=None, lw=1.0):
    """Retangulo com um canto chanfrado (assinatura do modelo)."""
    shp = rect(s, x, y, w, h, cor, forma=MSO_SHAPE.SNIP_1_RECTANGLE,
               linha=linha, lw=lw)
    try:
        shp.adjustments[0] = corte
    except Exception:
        pass
    return shp


def caixa(s, x, y, w, h, anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(int(x), int(y), int(w), int(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = 0; tf.margin_right = 0
    tf.margin_top = 0; tf.margin_bottom = 0
    return tb, tf


def txt(tf, texto, size=14, cor=INK, bold=False, font=REG, align=PP_ALIGN.LEFT,
        space_after=4, novo=False, leading=None, tracking=False):
    p = tf.paragraphs[0] if (not novo and not tf.paragraphs[0].runs) else tf.add_paragraph()
    p.alignment = align
    p.space_after = Pt(space_after)
    p.space_before = Pt(0)
    if leading is not None:
        p.line_spacing = leading
    r = p.add_run()
    r.text = texto
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.name = font
    r.font.color.rgb = cor
    return p


def tick(s, x, y, h=Inches(0.34), w=Inches(0.07), cor=ORANGE):
    """Barra vertical laranja antes de um titulo."""
    return rect(s, x, y, w, h, cor)


def seta(s, x, y, glifo="↗", size=26, cor=ORANGE):
    _, tf = caixa(s, x, y, Inches(0.7), Inches(0.7), anchor=MSO_ANCHOR.MIDDLE)
    txt(tf, glifo, size=size, cor=cor, bold=True, font=REG, align=PP_ALIGN.CENTER)


def fluted(s, x, y, w, h, base=PANEL):
    """Painel escuro 'ranhurado' que evoca as fotos estriadas do modelo."""
    rect(s, x, y, w, h, base)
    sw = Inches(0.055)
    n = int(w / sw)
    for i in range(n):
        if i % 2 == 0:
            rect(s, int(x + i * sw), y, int(sw * 0.62), h, STRIPE)
    return


def cabecalho(s, kicker_dir="APRESENTAÇÃO"):
    if not MOSTRAR_CABECALHO:
        return
    rect(s, Inches(0.55), Inches(0.42), Inches(0.09), Inches(0.14), ORANGE)
    _, tf = caixa(s, Inches(0.72), Inches(0.38), Inches(6.0), Inches(0.3))
    txt(tf, "SISTEMA ACADÊMICO DISTRIBUÍDO", size=9.5, cor=INK, bold=True)
    _, tf = caixa(s, Inches(9.3), Inches(0.34), Inches(3.45), Inches(0.5))
    txt(tf, kicker_dir, size=9, cor=GRAYTX, bold=True, align=PP_ALIGN.RIGHT, space_after=0)
    txt(tf, "UFOPA · SISTEMAS DISTRIBUÍDOS", size=9, cor=INK, bold=True,
        align=PP_ALIGN.RIGHT, novo=True, space_after=0)


def titulo_secao(s, kicker, linhas, y=Inches(0.85), cor_titulo=INK, size=33):
    """Kicker pequeno + titulo pesado em caixa-alta (varias linhas)."""
    _, tf = caixa(s, Inches(0.72), y, Inches(11.8), Inches(0.3))
    txt(tf, kicker.upper(), size=12, cor=ORANGE, bold=True)
    _, tf = caixa(s, Inches(0.72), y + Inches(0.4), Inches(12.2), Inches(0.62 * len(linhas) + 0.25))
    for i, ln in enumerate(linhas):
        txt(tf, ln.upper(), size=size, cor=cor_titulo, bold=True, font=HEAVY,
            novo=(i > 0), leading=0.98, space_after=0)


def chip_snip(s, x, y, w, h, cor_fundo, titulo, desc, cor_tit, cor_desc, corte=0.2):
    c = snip(s, x, y, w, h, cor_fundo, corte=corte)
    _, tf = caixa(s, x + Inches(0.22), y + Inches(0.2), w - Inches(0.5), h - Inches(0.35))
    txt(tf, titulo, size=15, cor=cor_tit, bold=True, font=SEMI, space_after=5)
    if desc:
        txt(tf, desc, size=11.5, cor=cor_desc, novo=True, leading=1.08)
    return c


# ============================================================================= #
# SLIDE 1 — CAPA
s = novo_slide()
cabecalho(s)
# painel ranhurado no topo
fluted(s, Inches(0.55), Inches(0.95), Inches(12.23), Inches(2.75))
seta(s, Inches(11.7), Inches(1.15), "↗", size=30, cor=ORANGE)
# titulo grande
_, tf = caixa(s, Inches(0.55), Inches(3.95), Inches(8.2), Inches(1.7))
txt(tf, "SISTEMA ACADÊMICO", size=52, cor=INK, bold=True, font=HEAVY, leading=0.98, space_after=0)
txt(tf, "DISTRIBUÍDO", size=52, cor=INK, bold=True, font=HEAVY, novo=True, leading=0.98)
# badge laranja com stat
b = snip(s, Inches(9.0), Inches(3.9), Inches(3.78), Inches(1.55), ORANGE, corte=0.22)
_, tf = caixa(s, Inches(9.3), Inches(4.02), Inches(3.2), Inches(1.35))
txt(tf, "3", size=44, cor=WHITE, bold=True, font=HEAVY, space_after=0)
txt(tf, "MICROSSERVIÇOS INDEPENDENTES", size=10.5, cor=WHITE, bold=True, novo=True)
seta(s, Inches(11.95), Inches(4.02), "↗", size=22, cor=WHITE)
# subtitulo
_, tf = caixa(s, Inches(0.58), Inches(5.75), Inches(8.0), Inches(1.2))
txt(tf, "Aplicação baseada em microsserviços — Alunos, Disciplinas e Matrículas — "
        "cada um com API REST e banco de dados próprios, comunicando-se via HTTP.",
    size=13, cor=GRAYTX, leading=1.28, space_after=0)
seta(s, Inches(0.5), Inches(6.7), "↙", size=24, cor=INK)

# ============================================================================= #
# SLIDE 2 — O QUE É O SISTEMA
s = novo_slide()
cabecalho(s)
titulo_secao(s, "Visão geral", ["O QUE É", "O SISTEMA"], size=44)
# bullets a esquerda
_, tf = caixa(s, Inches(0.72), Inches(2.75), Inches(6.6), Inches(3.6))
txt(tf, "Um sistema acadêmico dividido em três microsserviços independentes. "
        "Cada serviço:", size=14, cor=INK, leading=1.25, space_after=12)
for it in ["executa em seu próprio processo e porta;",
           "expõe sua própria API REST;",
           "é dono do seu próprio banco de dados (SQLite);",
           "conversa com os outros apenas por HTTP."]:
    p = tf.add_paragraph(); p.space_after = Pt(8); p.line_spacing = 1.12
    r = p.add_run(); r.text = "— "; r.font.name = SEMI; r.font.size = Pt(13); r.font.color.rgb = ORANGE; r.font.bold = True
    r2 = p.add_run(); r2.text = it; r2.font.name = REG; r2.font.size = Pt(13.5); r2.font.color.rgb = INK
# painel escuro a direita com os "numeros"
fluted(s, Inches(7.7), Inches(2.55), Inches(5.05), Inches(4.05))
seta(s, Inches(11.8), Inches(2.72), "↗", size=24, cor=ORANGE)
_, tf = caixa(s, Inches(8.05), Inches(2.95), Inches(4.4), Inches(0.4))
txt(tf, "EM NÚMEROS", size=11, cor=ORANGE, bold=True)
pares = [("3", "microsserviços independentes"),
         ("3", "bancos de dados (1 por serviço)"),
         ("1", "interface web que consome tudo"),
         ("HTTP", "comunicação entre serviços")]
yy = Inches(3.45)
for n, d in pares:
    _, tf = caixa(s, Inches(8.05), yy, Inches(4.4), Inches(0.75))
    txt(tf, n, size=26, cor=WHITE, bold=True, font=HEAVY, space_after=0)
    txt(tf, d, size=11, cor=RGBColor(0xC7, 0xC7, 0xC7), novo=True)
    yy += Inches(0.76)

# ============================================================================= #
# SLIDE 3 — ARQUITETURA (3 serviços em colunas 01/02/03)
s = novo_slide()
cabecalho(s)
titulo_secao(s, "Arquitetura", ["COMO O SISTEMA", "É ORGANIZADO"], size=44)
servs = [
    ("01", "ALUNOS", "8001", "CRUD de alunos: cadastro, edição, listagem e validação de dados.", "alunos.db"),
    ("02", "DISCIPLINAS", "8002", "CRUD de disciplinas: código único, carga horária e professor.", "disciplinas.db"),
    ("03", "MATRÍCULAS", "8003", "Matricula alunos em disciplinas; consulta os outros 2 serviços via HTTP.", "matriculas.db"),
]
x = Inches(0.72)
cw = Inches(3.9)
gap = Inches(0.13)
for i, (num, nome, porta, desc, banco) in enumerate(servs):
    if i > 0:
        rect(s, x - Inches(0.07), Inches(2.75), Pt(1.4), Inches(3.4), LINE)
    _, tf = caixa(s, x, Inches(2.7), cw, Inches(0.7))
    txt(tf, num, size=30, cor=ORANGE, bold=True, font=HEAVY)
    _, tf = caixa(s, x, Inches(3.5), cw, Inches(0.45))
    txt(tf, nome, size=18, cor=INK, bold=True, font=SEMI)
    ch = snip(s, x, Inches(3.98), Inches(1.15), Inches(0.36), INK, corte=0.28)
    _, tfc = caixa(s, x, Inches(4.02), Inches(1.15), Inches(0.3), anchor=MSO_ANCHOR.MIDDLE)
    txt(tfc, "porta " + porta, size=10.5, cor=WHITE, bold=True, align=PP_ALIGN.CENTER)
    _, tf = caixa(s, x, Inches(4.55), cw - Inches(0.2), Inches(1.2))
    txt(tf, desc, size=12.5, cor=GRAYTX, leading=1.18)
    _, tf = caixa(s, x, Inches(5.9), cw, Inches(0.3))
    txt(tf, banco, size=11, cor=INK, bold=True, font=MONO)
    x += cw + gap
_, tf = caixa(s, Inches(0.72), Inches(6.55), Inches(12.0), Inches(0.5))
txt(tf, "Comunicação entre serviços via HTTP — Matrículas pergunta aos serviços de "
        "Alunos e Disciplinas; não acessa os bancos deles.", size=12, cor=ORANGE_DK, bold=True)

# ============================================================================= #
# SLIDE 4 — PRINCÍPIOS
s = novo_slide()
cabecalho(s)
titulo_secao(s, "Conceitos", ["PRINCÍPIOS DE SISTEMAS", "DISTRIBUÍDOS"], size=42)
princ = [
    ("Serviços independentes", "Cada microsserviço roda em processo e porta próprios; pode ser iniciado, parado e escalado isoladamente."),
    ("Database per Service", "Cada serviço é dono dos seus dados. Matrículas não lê os bancos dos outros — pergunta via HTTP."),
    ("Comunicação por mensagens", "Os serviços cooperam por HTTP/REST, com acoplamento fraco e integração em tempo real."),
    ("Tolerância a falhas", "Se um serviço dependente cai, Matrículas responde 503 em vez de quebrar."),
]
posx = [Inches(0.72), Inches(6.75)]
posy = [Inches(2.5), Inches(4.5)]
i = 0
for py in posy:
    for px in posx:
        if i >= len(princ):
            break
        t, d = princ[i]
        cor_fundo = ORANGE if i == 0 else GRAYCHIP
        cor_t = WHITE if i == 0 else INK
        cor_d = RGBColor(0xFF, 0xE6, 0xDA) if i == 0 else GRAYTX
        chip_snip(s, px, py, Inches(5.85), Inches(1.75), cor_fundo, t, d, cor_t, cor_d, corte=0.16)
        i += 1
seta(s, Inches(12.0), Inches(2.5), "↗", size=22, cor=INK)

# ============================================================================= #
# SLIDE 5 — TECNOLOGIAS
s = novo_slide()
cabecalho(s)
titulo_secao(s, "Stack", ["TECNOLOGIAS UTILIZADAS"], size=44)
techs = [
    ("Python 3.12", "Linguagem base"),
    ("FastAPI", "Framework das APIs REST"),
    ("Uvicorn", "Servidor ASGI dos serviços"),
    ("SQLite", "Banco (1 por serviço)"),
    ("HTTPX", "Cliente HTTP entre serviços"),
    ("Pydantic", "Validação dos dados"),
    ("HTML/CSS/JS", "Interface web (SPA)"),
    ("http.server", "Servidor estático da interface"),
]
x0 = Inches(0.72); y0 = Inches(2.65)
cw = Inches(2.95); ch = Inches(1.55); gx = Inches(0.14); gy = Inches(0.25)
for idx, (nome, desc) in enumerate(techs):
    col = idx % 4; row = idx // 4
    x = x0 + col * (cw + gx); y = y0 + row * (ch + gy)
    destaque = idx in (1, 4)  # FastAPI e HTTPX em laranja
    cor_fundo = ORANGE if destaque else WHITE
    c = snip(s, x, y, cw, ch, cor_fundo, corte=0.14,
             linha=None if destaque else LINE, lw=1.0)
    _, tf = caixa(s, x + Inches(0.22), y + Inches(0.24), cw - Inches(0.5), Inches(0.5))
    txt(tf, nome, size=16, cor=(WHITE if destaque else INK), bold=True, font=SEMI)
    _, tf = caixa(s, x + Inches(0.22), y + Inches(0.78), cw - Inches(0.5), Inches(0.6))
    txt(tf, desc, size=11.5, cor=(RGBColor(0xFF, 0xE6, 0xDA) if destaque else GRAYTX), leading=1.1)

# ============================================================================= #
# SLIDE 6 — COMUNICAÇÃO ENTRE SERVIÇOS (destaque)
s = novo_slide()
cabecalho(s)
titulo_secao(s, "O coração do projeto", ["COMUNICAÇÃO ENTRE", "SERVIÇOS"], size=42)
_, tf = caixa(s, Inches(0.72), Inches(2.55), Inches(7.5), Inches(0.9))
txt(tf, "Ao criar uma matrícula, o serviço de Matrículas não confia nos ids "
        "recebidos: valida tudo perguntando aos outros serviços via HTTP.",
    size=13.5, cor=GRAYTX, leading=1.22)
# badge laranja grande a direita
b = snip(s, Inches(9.35), Inches(2.15), Inches(3.4), Inches(1.5), ORANGE, corte=0.2)
_, tf = caixa(s, Inches(9.65), Inches(2.28), Inches(3.0), Inches(1.3))
txt(tf, "HTTP", size=34, cor=WHITE, bold=True, font=HEAVY, space_after=0)
txt(tf, "VALIDAÇÃO DISTRIBUÍDA", size=10, cor=WHITE, bold=True, novo=True)
seta(s, Inches(11.95), Inches(2.28), "↗", size=20, cor=WHITE)
passos = [
    ("01", "POST /matriculas", "Cliente envia aluno_id e disciplina_id"),
    ("02", "GET /alunos/{id}", "Matrículas pergunta ao serviço de Alunos: existe?"),
    ("03", "GET /disciplinas/{id}", "Matrículas pergunta ao serviço de Disciplinas: existe?"),
    ("04", "INSERT no banco", "Só após as 2 confirmações, grava a matrícula"),
    ("05", "Resposta enriquecida", "Devolve a matrícula com os dados obtidos via HTTP"),
]
y = Inches(3.35)
for num, rota, desc in passos:
    _, tf = caixa(s, Inches(0.72), y, Inches(0.75), Inches(0.5))
    txt(tf, num, size=20, cor=ORANGE, bold=True, font=HEAVY)
    r = snip(s, Inches(1.6), y + Inches(0.02), Inches(2.95), Inches(0.42), INK, corte=0.26)
    _, tfc = caixa(s, Inches(1.6), y + Inches(0.02), Inches(2.95), Inches(0.42), anchor=MSO_ANCHOR.MIDDLE)
    txt(tfc, rota, size=12, cor=WHITE, bold=True, font=MONO, align=PP_ALIGN.CENTER)
    _, tf = caixa(s, Inches(4.75), y + Inches(0.05), Inches(8.0), Inches(0.45))
    txt(tf, desc, size=13, cor=INK)
    y += Inches(0.62)
_, tf = caixa(s, Inches(0.72), y + Inches(0.05), Inches(12.0), Inches(0.4))
txt(tf, "Aluno/disciplina inexistente → 400  ·  serviço fora do ar → 503  ·  matrícula duplicada → 409",
    size=12, cor=ORANGE_DK, bold=True)

# ============================================================================= #
# SLIDE 7 — ENDPOINTS (tabela)
s = novo_slide()
cabecalho(s)
titulo_secao(s, "API REST", ["ENDPOINTS IMPLEMENTADOS"], size=42)
dados = [
    ("SERVIÇO", "MÉTODO", "ROTA", "FUNÇÃO"),
    ("Alunos", "GET/POST/PUT/DELETE", "/alunos[/{id}]", "CRUD completo de alunos"),
    ("Disciplinas", "GET/POST/PUT/DELETE", "/disciplinas[/{id}]", "CRUD completo de disciplinas"),
    ("Matrículas", "POST", "/matriculas", "Criar (valida via HTTP)"),
    ("Matrículas", "GET", "/matriculas/{id}", "Detalhar (dados via HTTP)"),
    ("Matrículas", "GET", "/alunos/{id}/matriculas", "Disciplinas do aluno (via HTTP)"),
    ("Matrículas", "DELETE", "/matriculas/{id}", "Cancelar matrícula"),
]
x0 = Inches(0.72); y0 = Inches(2.65)
larg = [Inches(2.1), Inches(3.5), Inches(3.6), Inches(2.7)]
rh = Inches(0.6)
for ri, linha in enumerate(dados):
    x = x0
    for ci, val in enumerate(linha):
        if ri == 0:
            cor = INK
        else:
            cor = WHITE if ri % 2 else RGBColor(0xE9, 0xE7, 0xE1)
        cel = rect(s, x, y0 + ri * rh, larg[ci], rh, cor)
        tf = cel.text_frame; tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = Inches(0.14)
        p = tf.paragraphs[0]
        r = p.add_run(); r.text = val
        r.font.name = MONO if (ci in (1, 2) and ri > 0) else (SEMI if ci == 0 else REG)
        r.font.size = Pt(11.5 if ri > 0 else 11)
        r.font.bold = (ri == 0) or (ci == 0)
        r.font.color.rgb = WHITE if ri == 0 else (ORANGE_DK if ci == 0 else INK)
        x += larg[ci]
# barrinha laranja no topo da coluna 1 do header
rect(s, x0, y0, Inches(2.1), Pt(3.5), ORANGE)

# ============================================================================= #
# SLIDE 8 — INTERFACE WEB
s = novo_slide()
cabecalho(s)
titulo_secao(s, "Interface", ["INTERFACE WEB", "LOCALHOST:8080"], size=42)
_, tf = caixa(s, Inches(0.72), Inches(2.5), Inches(11.9), Inches(0.7))
txt(tf, "Uma SPA consome os três serviços direto do navegador. Toda a regra de "
        "negócio continua nos microsserviços — a interface apenas consome as APIs.",
    size=13.5, cor=GRAYTX, leading=1.22)
feats = [
    ("Visão geral", "Painel com totais e o diagrama da arquitetura"),
    ("CRUD visual", "Criar, editar, excluir e buscar Alunos e Disciplinas"),
    ("Matrículas", "Validação distribuída visível na própria tela"),
    ("Status em tempo real", "Cada serviço aparece como online / offline"),
    ("Tema claro/escuro", "Alternância de tema na interface"),
    ("Sem dependências", "Servida pela biblioteca padrão do Python"),
]
x0 = Inches(0.72); y0 = Inches(3.15)
cw = Inches(3.9); ch = Inches(1.5); gx = Inches(0.18); gy = Inches(0.22)
for idx, (t, d) in enumerate(feats):
    col = idx % 3; row = idx // 3
    x = x0 + col * (cw + gx); y = y0 + row * (ch + gy)
    destaque = idx == 2
    cor_fundo = ORANGE if destaque else WHITE
    snip(s, x, y, cw, ch, cor_fundo, corte=0.13, linha=None if destaque else LINE)
    _, tf = caixa(s, x + Inches(0.24), y + Inches(0.22), cw - Inches(0.5), Inches(0.5))
    txt(tf, t, size=15.5, cor=(WHITE if destaque else INK), bold=True, font=SEMI)
    _, tf = caixa(s, x + Inches(0.24), y + Inches(0.72), cw - Inches(0.5), Inches(0.65))
    txt(tf, d, size=11.5, cor=(RGBColor(0xFF, 0xE6, 0xDA) if destaque else GRAYTX), leading=1.12)

# ============================================================================= #
# SLIDE 9 — COMO EXECUTAR
s = novo_slide()
cabecalho(s)
titulo_secao(s, "Execução", ["COMO RODAR O SISTEMA"], size=44)
_, tf = caixa(s, Inches(0.72), Inches(2.6), Inches(11.0), Inches(0.35))
txt(tf, "FORMA MAIS SIMPLES (RECOMENDADA)", size=12, cor=INK, bold=True, font=SEMI)
# terminal (painel escuro)
rect(s, Inches(0.72), Inches(3.05), Inches(11.9), Inches(1.5), PANEL)
rect(s, Inches(0.72), Inches(3.05), Inches(0.09), Inches(1.5), ORANGE)
tf = caixa(s, Inches(1.0), Inches(3.22), Inches(11.4), Inches(1.2))[1]
cmds = [("pip install -r requirements.txt", RGBColor(0x9C, 0xDC, 0xFE)),
        ("python iniciar.py", RGBColor(0x8B, 0xE0, 0x9E)),
        ("# sobe os 3 serviços + interface e abre o navegador", RGBColor(0x86, 0x8B, 0x94)),
        ("# Windows: duplo-clique em INICIAR.bat", RGBColor(0x86, 0x8B, 0x94))]
for i, (ln, cor) in enumerate(cmds):
    txt(tf, ln, size=14, cor=cor, font=MONO, novo=(i > 0), space_after=2)
# enderecos como chips chanfrados
_, tf = caixa(s, Inches(0.72), Inches(4.85), Inches(11.0), Inches(0.35))
txt(tf, "SERVIÇOS NO AR", size=12, cor=INK, bold=True, font=SEMI)
end = [("Alunos", "localhost:8001"), ("Disciplinas", "localhost:8002"),
       ("Matrículas", "localhost:8003"), ("Interface", "localhost:8080")]
x = Inches(0.72)
for i, (nome, url) in enumerate(end):
    cor_fundo = ORANGE if i == 3 else WHITE
    snip(s, x, Inches(5.3), Inches(2.85), Inches(1.05), cor_fundo, corte=0.16,
         linha=None if i == 3 else LINE)
    _, tf = caixa(s, x + Inches(0.22), Inches(5.46), Inches(2.5), Inches(0.4))
    txt(tf, nome, size=14.5, cor=(WHITE if i == 3 else INK), bold=True, font=SEMI)
    _, tf = caixa(s, x + Inches(0.22), Inches(5.86), Inches(2.5), Inches(0.4))
    txt(tf, url, size=12.5, cor=(WHITE if i == 3 else ORANGE_DK), bold=True, font=MONO)
    x += Inches(2.95)

# ============================================================================= #
# SLIDE 10 — VERIFICAÇÃO / TESTES
s = novo_slide()
cabecalho(s)
titulo_secao(s, "Validação", ["O QUE FOI TESTADO", "E FUNCIONA"], size=42)
checks = [
    "Health-check dos 3 serviços respondendo online",
    "CRUD completo de Alunos e de Disciplinas",
    "Validação de dados (e-mail inválido → 422)",
    "Matrícula criada com validação via HTTP (201)",
    "Resposta enriquecida com dados de Aluno e Disciplina",
    "Aluno inexistente bloqueado (400) — validação distribuída",
    "Matrícula duplicada bloqueada (409) — regra de negócio",
    "Consultas enriquecidas e DELETE em cascata OK",
]
x0 = Inches(0.72); y0 = Inches(2.55)
cw = Inches(5.85); ch = Inches(0.82); gx = Inches(0.18); gy = Inches(0.2)
for idx, c in enumerate(checks):
    col = idx % 2; row = idx // 2
    x = x0 + col * (cw + gx); y = y0 + row * (ch + gy)
    snip(s, x, y, cw, ch, WHITE, corte=0.1, linha=LINE)
    bad = snip(s, x + Inches(0.18), y + Inches(0.21), Inches(0.42), Inches(0.42), ORANGE, corte=0.3)
    _, tfb = caixa(s, x + Inches(0.18), y + Inches(0.21), Inches(0.42), Inches(0.42), anchor=MSO_ANCHOR.MIDDLE)
    txt(tfb, "✓", size=15, cor=WHITE, bold=True, align=PP_ALIGN.CENTER)
    _, tf = caixa(s, x + Inches(0.78), y + Inches(0.13), cw - Inches(1.0), Inches(0.6), anchor=MSO_ANCHOR.MIDDLE)
    txt(tf, c, size=12.5, cor=INK, leading=1.05)

# ============================================================================= #
# SLIDE 11 — CONCLUSÃO
s = novo_slide(INK)
# cabecalho omitido no fecho (fundo escuro) para nao poluir a arte
_, tf = caixa(s, Inches(0.72), Inches(1.8), Inches(9.0), Inches(0.4))
txt(tf, "CONCLUSÃO", size=13, cor=ORANGE, bold=True)
_, tf = caixa(s, Inches(0.72), Inches(2.25), Inches(12.2), Inches(1.9))
txt(tf, "MICROSSERVIÇOS INDEPENDENTES,", size=44, cor=WHITE, bold=True, font=HEAVY, leading=1.0, space_after=0)
txt(tf, "COOPERANDO POR HTTP.", size=44, cor=ORANGE, bold=True, font=HEAVY, novo=True, leading=1.0)
_, tf = caixa(s, Inches(0.72), Inches(4.35), Inches(11.6), Inches(1.8))
txt(tf, "Os três serviços rodam isolados, cada um com API REST e banco SQLite "
        "próprios. A comunicação entre serviços foi demonstrada na criação de "
        "matrículas — com validação distribuída e enriquecimento de dados em "
        "tempo real. Uma interface web consome tudo no navegador.",
    size=15, cor=RGBColor(0xC9, 0xCA, 0xCC), leading=1.3, space_after=14)
txt(tf, "Todos os requisitos obrigatórios do projeto foram atendidos.",
    size=15, cor=WHITE, bold=True, novo=True)
# badge de fechamento
b = snip(s, Inches(9.2), Inches(6.35), Inches(3.55), Inches(0.75), ORANGE, corte=0.24)
_, tf = caixa(s, Inches(9.45), Inches(6.35), Inches(3.1), Inches(0.75), anchor=MSO_ANCHOR.MIDDLE)
txt(tf, "UFOPA · SISTEMAS DISTRIBUÍDOS", size=11, cor=WHITE, bold=True)
seta(s, Inches(0.5), Inches(6.5), "↗", size=26, cor=ORANGE)


# ----------------------------------------------------------------------------- #
prs.save("Slides_Sistema_Academico_Distribuido.pptx")
print("Slides gerados:", len(prs.slides._sldIdLst))
