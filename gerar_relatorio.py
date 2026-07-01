"""
Gera o relatório PDF (passo a passo) do que foi feito no projeto.
Usa ReportLab. Sem cabeçalho/rodapé/numeração de página.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, ListFlowable, ListItem
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

AZUL = HexColor("#1F3A5F")
CINZA = HexColor("#444444")
CINZA_CLARO = HexColor("#EEF1F5")
VERDE = HexColor("#1B7F3B")

styles = getSampleStyleSheet()

H1 = ParagraphStyle("H1", parent=styles["Heading1"], fontName="Helvetica-Bold",
                    fontSize=20, textColor=AZUL, spaceAfter=4, leading=24)
SUB = ParagraphStyle("SUB", parent=styles["Normal"], fontName="Helvetica",
                     fontSize=10.5, textColor=CINZA, spaceAfter=14, leading=14)
H2 = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold",
                    fontSize=13.5, textColor=AZUL, spaceBefore=14, spaceAfter=6, leading=17)
BODY = ParagraphStyle("BODY", parent=styles["Normal"], fontName="Helvetica",
                      fontSize=10, textColor=CINZA, alignment=TA_JUSTIFY,
                      spaceAfter=6, leading=15)
BULLET = ParagraphStyle("BULLET", parent=BODY, spaceAfter=2)
CODE = ParagraphStyle("CODE", parent=styles["Normal"], fontName="Courier",
                      fontSize=8.3, textColor=HexColor("#1A1A1A"), leading=11)
CODE_OK = ParagraphStyle("CODE_OK", parent=CODE, textColor=VERDE)
CELL = ParagraphStyle("CELL", parent=styles["Normal"], fontName="Helvetica",
                      fontSize=8.8, textColor=CINZA, leading=12)
CELL_B = ParagraphStyle("CELL_B", parent=CELL, fontName="Helvetica-Bold", textColor=AZUL)


def h2(txt):
    return Paragraph(txt, H2)


def body(txt):
    return Paragraph(txt, BODY)


def bullets(items):
    return ListFlowable(
        [ListItem(Paragraph(t, BULLET), leftIndent=6, value="•") for t in items],
        bulletType="bullet", start="•", leftIndent=12,
    )


def tabela(dados, larguras, header=True):
    t = Table(dados, colWidths=larguras, hAlign="LEFT")
    estilo = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#C8D0DA")),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("ROWBACKGROUNDS", (0, 1 if header else 0), (-1, -1), [HexColor("#FFFFFF"), CINZA_CLARO]),
    ]
    if header:
        estilo += [
            ("BACKGROUND", (0, 0), (-1, 0), AZUL),
            ("TEXTCOLOR", (0, 0), (-1, 0), HexColor("#FFFFFF")),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 9),
        ]
    t.setStyle(TableStyle(estilo))
    return t


def code_block(linhas, ok_marker="[OK"):
    """Bloco de código/saída de terminal com fundo claro; linhas [OK ] em verde."""
    flows = []
    for ln in linhas:
        st = CODE_OK if ok_marker in ln else CODE
        safe = ln.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        flows.append(Paragraph(safe or "&nbsp;", st))
    inner = Table([[f] for f in flows], colWidths=[165 * mm])
    inner.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HexColor("#F5F6F8")),
        ("BOX", (0, 0), (-1, -1), 0.5, HexColor("#C8D0DA")),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 1),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
    ]))
    return inner


# --------------------------------------------------------------------------- #
story = []

# Título (não é capa: é o cabeçalho do documento)
story.append(Paragraph("Relatório do Projeto Final — Sistemas Distribuídos", H1))
story.append(Paragraph(
    "Sistema Acadêmico Distribuído baseado em microsserviços (Alunos, Disciplinas e Matrículas) — "
    "Bacharelado em Sistemas de Informação, UFOPA. Documento descreve, passo a passo, o que foi "
    "construído, executado e testado.", SUB))

# 1. Objetivo
story.append(h2("1. Objetivo"))
story.append(body(
    "Desenvolver uma aplicação baseada em microsserviços que demonstre os conceitos de Sistemas "
    "Distribuídos: serviços independentes, cada um com sua própria API REST e seu próprio banco de "
    "dados, comunicando-se entre si via HTTP. O tema é um Sistema Acadêmico composto por três "
    "microsserviços: <b>Alunos</b>, <b>Disciplinas</b> e <b>Matrículas</b>."))

# 2. Tecnologias e ambiente
story.append(h2("2. Tecnologias e ambiente"))
story.append(bullets([
    "<b>Python 3.12.10</b> — linguagem base (instalado via winget durante a execução).",
    "<b>FastAPI 0.138</b> — framework para as APIs REST.",
    "<b>Uvicorn 0.49</b> — servidor ASGI que executa cada serviço.",
    "<b>SQLite</b> — banco de dados local, um arquivo por serviço.",
    "<b>HTTPX 0.28</b> — cliente HTTP usado na comunicação entre serviços.",
    "<b>Pydantic / email-validator</b> — validação de dados de entrada.",
    "<b>HTML + CSS + JavaScript</b> — interface web (SPA) que consome os três serviços.",
    "<b>http.server (stdlib)</b> — servidor estático que entrega a interface, sem dependências extras.",
]))

# 3. Arquitetura
story.append(h2("3. Arquitetura adotada"))
story.append(body(
    "Cada microsserviço roda em um processo e porta próprios, com banco de dados isolado "
    "(<i>Database per Service</i>). O serviço de Matrículas não acessa os bancos dos demais: ele "
    "consulta os serviços de Alunos e Disciplinas <b>via HTTP</b> para validar e enriquecer os dados, "
    "caracterizando o acoplamento fraco típico de sistemas distribuídos."))
story.append(Spacer(1, 4))
story.append(tabela(
    [["Serviço", "Porta", "Responsabilidade", "Banco próprio"],
     [Paragraph("Alunos", CELL_B), "8001", Paragraph("CRUD de alunos", CELL), "alunos.db"],
     [Paragraph("Disciplinas", CELL_B), "8002", Paragraph("CRUD de disciplinas", CELL), "disciplinas.db"],
     [Paragraph("Matrículas", CELL_B), "8003",
      Paragraph("Matricula alunos em disciplinas; consome os outros serviços via HTTP", CELL),
      "matriculas.db"]],
    larguras=[28 * mm, 16 * mm, 86 * mm, 35 * mm]))
story.append(Spacer(1, 6))
story.append(code_block([
    "                      CLIENTE (HTTP / curl)",
    "                                |",
    "        +-----------------------+-----------------------+",
    "        v                       v                       v",
    "  [ Alunos :8001 ]      [ Disciplinas :8002 ]    [ Matriculas :8003 ]",
    "   FastAPI+SQLite         FastAPI+SQLite           FastAPI+SQLite",
    "        ^                       ^                       |",
    "        |  GET /alunos/{id}     |  GET /disciplinas/{id}|",
    "        +-----------------------+-----------------------+",
    "              comunicacao entre servicos via HTTP (httpx)",
], ok_marker="###"))

# 4. Passo a passo
story.append(h2("4. Passo a passo do que foi feito"))
passos = [
    ("Preparação do ambiente",
     "Verificou-se que o Python não estava instalado. Instalou-se o Python 3.12.10 via winget e, em "
     "seguida, as dependências do projeto (FastAPI, Uvicorn, HTTPX, Pydantic/email-validator)."),
    ("Estrutura do projeto",
     "Criou-se a pasta <b>Sistema_Academico_Distribuido</b> com três subpastas independentes, uma "
     "por microsserviço, cada uma com main.py (API), models.py (modelos/validação Pydantic) e "
     "database.py (acesso ao SQLite)."),
    ("Serviço de Alunos (porta 8001)",
     "Implementou-se a API REST com CRUD completo (GET, POST, PUT, DELETE), banco SQLite próprio e "
     "validação de dados (nome, matrícula única, e-mail válido, curso)."),
    ("Serviço de Disciplinas (porta 8002)",
     "Implementou-se a API REST com CRUD completo, banco SQLite próprio e validação (código único, "
     "carga horária maior que zero, professor)."),
    ("Serviço de Matrículas (porta 8003)",
     "Implementou-se o serviço que matricula um aluno em uma disciplina. Antes de gravar, ele consulta "
     "via HTTP os serviços de Alunos e Disciplinas para confirmar que ambos existem, e enriquece a "
     "resposta com os dados completos obtidos em tempo real. Possui banco SQLite próprio guardando "
     "apenas as referências (ids)."),
    ("Interface web (porta 8080)",
     "Construiu-se uma interface web (SPA em HTML/CSS/JavaScript) que consome os três microsserviços "
     "direto do navegador via fetch/HTTP. Ela oferece CRUD completo de Alunos e Disciplinas, criação "
     "de Matrículas (com a validação distribuída visível na tela), status online/offline em tempo real "
     "de cada serviço e tema claro/escuro. Para liberar o acesso do navegador às APIs, habilitou-se "
     "CORS nos serviços. A interface é entregue por um servidor estático da biblioteca padrão "
     "(servir_interface.py) na porta 8080."),
    ("Inicializador único",
     "Criou-se o iniciar.py (e o atalho INICIAR.bat para duplo-clique no Windows), que sobe os três "
     "serviços e a interface com um só comando, aguarda cada porta responder e abre o navegador "
     "automaticamente. Mantém-se também o iniciar_servicos.ps1 como alternativa em PowerShell."),
    ("Documentação",
     "Escreveu-se o README com arquitetura, endpoints, instruções de execução e a seção da interface "
     "web; gerou-se este relatório em PDF descrevendo todo o processo."),
    ("Execução dos serviços",
     "Subiram-se os três serviços com Uvicorn mais a interface. O health-check das portas 8001, 8002 e "
     "8003 respondeu \"online\" para os três."),
    ("Verificação do funcionamento",
     "Exercitou-se, via requisições HTTP, o CRUD de cada serviço, a validação de dados e — "
     "principalmente — a comunicação entre serviços (criação de matrícula com validação distribuída). "
     "Todos os comportamentos esperados foram confirmados."),
]
story.append(ListFlowable(
    [ListItem(Paragraph(f"<b>{t}.</b> {d}", BODY), value=i + 1, leftIndent=6)
     for i, (t, d) in enumerate(passos)],
    bulletType="1", leftIndent=14,
))

# 5. Endpoints
story.append(h2("5. Endpoints implementados"))
story.append(tabela(
    [["Serviço", "Método", "Rota", "Função"],
     ["Alunos", "GET", "/alunos", "Listar"],
     ["Alunos", "GET", "/alunos/{id}", "Detalhar"],
     ["Alunos", "POST", "/alunos", "Criar"],
     ["Alunos", "PUT", "/alunos/{id}", "Atualizar"],
     ["Alunos", "DELETE", "/alunos/{id}", "Remover"],
     ["Disciplinas", "GET / POST / PUT / DELETE", "/disciplinas[/{id}]", "CRUD completo"],
     ["Matrículas", "POST", "/matriculas", "Criar (valida via HTTP)"],
     ["Matrículas", "GET", "/matriculas/{id}", "Detalhar (dados via HTTP)"],
     ["Matrículas", "GET", "/alunos/{id}/matriculas", "Disciplinas do aluno (via HTTP)"],
     ["Matrículas", "DELETE", "/matriculas/{id}", "Cancelar"]],
    larguras=[26 * mm, 44 * mm, 50 * mm, 45 * mm]))

# 5.1 Interface web
story.append(h2("6. Interface web (localhost:8080)"))
story.append(body(
    "Além das APIs, o projeto inclui uma <b>interface web</b> que consome os três microsserviços "
    "diretamente do navegador (via fetch/HTTP, como qualquer cliente do sistema). Toda a regra de "
    "negócio e a comunicação entre serviços permanecem nos microsserviços — a interface apenas consome "
    "as APIs. Ela é entregue por um servidor estático da biblioteca padrão do Python, na porta 8080, e "
    "oferece:"))
story.append(bullets([
    "<b>Visão geral</b> — painel com totais e o diagrama da arquitetura;",
    "<b>CRUD completo</b> de Alunos e Disciplinas (criar, editar, excluir, listar/buscar);",
    "<b>Matrículas</b> — ao matricular, a validação distribuída (consulta aos serviços de Alunos e "
    "Disciplinas via HTTP) fica visível na própria tela;",
    "<b>Status em tempo real</b> de cada serviço (online/offline) e tema claro/escuro.",
]))

# 6. Como executar
story.append(h2("7. Como executar"))
story.append(body(
    "Forma mais simples (recomendada): instalar as dependências uma vez e subir <b>tudo</b> — os três "
    "serviços e a interface — com um único comando. No Windows, basta dar duplo-clique em INICIAR.bat."))
story.append(code_block([
    "pip install -r requirements.txt",
    "python iniciar.py            # sobe os 3 servicos + interface e abre o navegador",
    "                             # Windows: duplo-clique em INICIAR.bat",
], ok_marker="###"))
story.append(Spacer(1, 4))
story.append(body("Forma manual (um terminal por serviço):"))
story.append(code_block([
    "cd servico_alunos      && uvicorn main:app --port 8001",
    "cd servico_disciplinas && uvicorn main:app --port 8002",
    "cd servico_matriculas  && uvicorn main:app --port 8003",
    "python servir_interface.py   # interface web em :8080",
], ok_marker="###"))
story.append(Spacer(1, 4))
story.append(body(
    "Serviços disponíveis em http://localhost:8001 (Alunos), http://localhost:8002 (Disciplinas), "
    "http://localhost:8003 (Matrículas) e a interface em http://localhost:8080 — acessíveis por "
    "navegador, curl ou qualquer cliente HTTP."))

# 7. Verificação do funcionamento
story.append(h2("8. Verificação do funcionamento"))
story.append(body(
    "Com os três serviços no ar, o sistema foi exercitado via requisições HTTP, cobrindo o CRUD, a "
    "validação de dados e a comunicação entre serviços. Resumo dos comportamentos verificados:"))
story.append(code_block([
    "1) HEALTH-CHECK DOS TRES SERVICOS",
    "  [OK  ] Alunos online      -> {'servico': 'alunos', 'status': 'online'}",
    "  [OK  ] Disciplinas online -> {'servico': 'disciplinas', 'status': 'online'}",
    "  [OK  ] Matriculas online  -> {'servico': 'matriculas', 'status': 'online'}",
    "2) ALUNOS - CREATE        [OK  ] POST /alunos -> 201",
    "3) ALUNOS - VALIDACAO     [OK  ] e-mail invalido -> 422 (rejeitado)",
    "4) DISCIPLINAS - CREATE   [OK  ] POST /disciplinas -> 201",
    "5) ALUNOS - READ/UPDATE   [OK  ] GET e PUT /alunos/{id}",
    "6) MATRICULAS - CREATE (comunicacao HTTP)",
    "  [OK  ] POST /matriculas -> 201",
    "  [OK  ] matricula contem dados do ALUNO obtidos via HTTP",
    "  [OK  ] matricula contem dados da DISCIPLINA obtidos via HTTP",
    "7) MATRICULAS - VALIDACAO DISTRIBUIDA",
    "  [OK  ] matricula com aluno inexistente -> 400 ('Aluno 99999 nao existe')",
    "8) MATRICULAS - REGRA DE NEGOCIO",
    "  [OK  ] matricula duplicada -> 409",
    "9) MATRICULAS - CONSULTAS ENRIQUECIDAS (via HTTP)",
    "  [OK  ] GET /matriculas/{id} -> 200",
    "  [OK  ] GET /alunos/{id}/matriculas (total = 1)",
    "10) DELETE  [OK  ] matricula, aluno e disciplina removidos (200)",
    "",
    "RESULTADO: todos os comportamentos verificados com sucesso [OK]",
]))

# 8. Requisitos x entrega
story.append(h2("9. Atendimento aos requisitos obrigatórios"))
story.append(tabela(
    [["Requisito obrigatório", "Status"],
     [Paragraph("Cada microsserviço executa independentemente", CELL), Paragraph("Atendido", CELL_B)],
     [Paragraph("Cada serviço possui sua própria API REST", CELL), Paragraph("Atendido", CELL_B)],
     [Paragraph("Cada serviço possui banco de dados próprio (SQLite)", CELL), Paragraph("Atendido", CELL_B)],
     [Paragraph("Comunicação entre serviços via HTTP", CELL), Paragraph("Atendido", CELL_B)],
     [Paragraph("Implementação das operações CRUD", CELL), Paragraph("Atendido", CELL_B)],
     [Paragraph("Validação básica de dados", CELL), Paragraph("Atendido", CELL_B)],
     [Paragraph("README explicando arquitetura e execução", CELL), Paragraph("Atendido", CELL_B)],
     [Paragraph("Interface web consumindo os serviços (extra)", CELL), Paragraph("Atendido", CELL_B)]],
    larguras=[130 * mm, 35 * mm]))

# 9. Conclusão
story.append(h2("10. Conclusão"))
story.append(body(
    "O Sistema Acadêmico Distribuído foi construído, executado e verificado com sucesso. Os três "
    "microsserviços rodam de forma independente, cada um com API REST e banco SQLite próprios, e a "
    "comunicação entre serviços via HTTP foi demonstrada na criação de matrículas — incluindo a "
    "validação distribuída (rejeição de aluno/disciplina inexistentes) e o enriquecimento de dados em "
    "tempo real. Todos os requisitos obrigatórios do projeto foram atendidos."))


def build():
    doc = SimpleDocTemplate(
        "Relatorio_Projeto_Final_Sistemas_Distribuidos.pdf",
        pagesize=A4,
        leftMargin=22 * mm, rightMargin=22 * mm,
        topMargin=20 * mm, bottomMargin=20 * mm,
        title="Relatorio do Projeto Final - Sistemas Distribuidos",
    )
    doc.build(story)
    print("PDF gerado com sucesso.")


if __name__ == "__main__":
    build()
