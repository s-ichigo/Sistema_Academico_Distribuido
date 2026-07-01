"""
Gera o RELATORIO DE DESENVOLVIMENTO do projeto (processo de construcao,
decisoes tecnicas, implementacao, desafios e testes).
Usa ReportLab. Sem cabecalho/rodape/numeracao de pagina.
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, ListFlowable, ListItem
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

AZUL = HexColor("#1F3A5F")
AZUL_CLARO = HexColor("#2E5A8C")
CINZA = HexColor("#444444")
CINZA_CLARO = HexColor("#EEF1F5")
VERDE = HexColor("#1B7F3B")
LARANJA = HexColor("#C2451A")

styles = getSampleStyleSheet()

H1 = ParagraphStyle("H1", parent=styles["Heading1"], fontName="Helvetica-Bold",
                    fontSize=20, textColor=AZUL, spaceAfter=4, leading=24)
SUB = ParagraphStyle("SUB", parent=styles["Normal"], fontName="Helvetica",
                     fontSize=10.5, textColor=CINZA, spaceAfter=14, leading=14)
H2 = ParagraphStyle("H2", parent=styles["Heading2"], fontName="Helvetica-Bold",
                    fontSize=13.5, textColor=AZUL, spaceBefore=14, spaceAfter=6, leading=17)
H3 = ParagraphStyle("H3", parent=styles["Heading3"], fontName="Helvetica-Bold",
                    fontSize=11, textColor=AZUL_CLARO, spaceBefore=8, spaceAfter=3, leading=14)
BODY = ParagraphStyle("BODY", parent=styles["Normal"], fontName="Helvetica",
                      fontSize=10, textColor=CINZA, alignment=TA_JUSTIFY,
                      spaceAfter=6, leading=15)
BULLET = ParagraphStyle("BULLET", parent=BODY, spaceAfter=2)
CODE = ParagraphStyle("CODE", parent=styles["Normal"], fontName="Courier",
                      fontSize=8.3, textColor=HexColor("#1A1A1A"), leading=11)
CELL = ParagraphStyle("CELL", parent=styles["Normal"], fontName="Helvetica",
                      fontSize=8.8, textColor=CINZA, leading=12)
CELL_B = ParagraphStyle("CELL_B", parent=CELL, fontName="Helvetica-Bold", textColor=AZUL)


def h2(txt):
    return Paragraph(txt, H2)


def h3(txt):
    return Paragraph(txt, H3)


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


def code_block(linhas):
    flows = []
    for ln in linhas:
        safe = ln.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        flows.append(Paragraph(safe or "&nbsp;", CODE))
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

story.append(Paragraph("Relatório de Desenvolvimento", H1))
story.append(Paragraph(
    "Sistema Acadêmico Distribuído — arquitetura de microsserviços (Alunos, Disciplinas e "
    "Matrículas). Bacharelado em Sistemas de Informação, UFOPA. Este documento descreve o "
    "<b>processo de desenvolvimento</b>: decisões de arquitetura, implementação de cada serviço, "
    "comunicação distribuída, desafios técnicos enfrentados e verificação.", SUB))

# 1. Visão do desenvolvimento
story.append(h2("1. Visão geral do desenvolvimento"))
story.append(body(
    "O sistema foi desenvolvido de forma incremental, um microsserviço por vez, começando pelos "
    "serviços autônomos (Alunos e Disciplinas) e terminando pelo serviço que depende dos demais "
    "(Matrículas), onde se concentra a comunicação distribuída. Cada serviço foi construído com a "
    "mesma organização interna, o que padronizou o código e acelerou o desenvolvimento. Ao final, "
    "acrescentaram-se uma interface web e um inicializador único para facilitar a execução e a "
    "demonstração."))
story.append(bullets([
    "<b>3 microsserviços</b> independentes em Python/FastAPI, ~518 linhas de API somadas.",
    "<b>3 bancos SQLite</b> isolados (um por serviço) — padrão <i>Database per Service</i>.",
    "<b>1 interface web</b> (SPA, ~994 linhas de HTML/CSS/JS) consumindo os três serviços.",
    "<b>Automação</b> de inicialização (iniciar.py / INICIAR.bat) subindo tudo com um comando.",
]))

# 2. Ambiente e metodologia
story.append(h2("2. Ambiente e ferramentas"))
story.append(body(
    "O desenvolvimento partiu de uma máquina Windows sem Python instalado. Instalou-se o "
    "<b>Python 3.12</b> (via winget) e, em seguida, as dependências do projeto declaradas em "
    "requirements.txt. As ferramentas e bibliotecas utilizadas foram:"))
story.append(tabela(
    [["Ferramenta / biblioteca", "Papel no desenvolvimento"],
     [Paragraph("FastAPI", CELL_B), Paragraph("Framework das APIs REST; validação automática e tipagem", CELL)],
     [Paragraph("Uvicorn", CELL_B), Paragraph("Servidor ASGI que executa cada serviço em sua porta", CELL)],
     [Paragraph("SQLite (sqlite3)", CELL_B), Paragraph("Banco de dados local, um arquivo por serviço", CELL)],
     [Paragraph("HTTPX", CELL_B), Paragraph("Cliente HTTP para a comunicação entre serviços", CELL)],
     [Paragraph("Pydantic / email-validator", CELL_B), Paragraph("Modelagem e validação dos dados de entrada", CELL)],
     [Paragraph("http.server (stdlib)", CELL_B), Paragraph("Servidor estático que entrega a interface web", CELL)]],
    larguras=[55 * mm, 110 * mm]))

# 3. Decisões de arquitetura
story.append(h2("3. Decisões de arquitetura"))
story.append(body(
    "As principais decisões técnicas foram tomadas para refletir, na prática, os conceitos de "
    "Sistemas Distribuídos exigidos pelo trabalho:"))
story.append(tabela(
    [["Decisão", "Justificativa"],
     [Paragraph("Microsserviços separados por domínio", CELL_B),
      Paragraph("Alunos, Disciplinas e Matrículas são responsabilidades distintas; cada uma vira um serviço independente, iniciado e escalado isoladamente.", CELL)],
     [Paragraph("Um banco por serviço (SQLite)", CELL_B),
      Paragraph("Cada serviço é dono dos seus dados. Matrículas guarda apenas referências (ids); não acessa os bancos dos outros.", CELL)],
     [Paragraph("Comunicação via HTTP/REST", CELL_B),
      Paragraph("Integração por mensagens, com acoplamento fraco. Matrículas consulta os outros em tempo real via HTTPX.", CELL)],
     [Paragraph("Validação em duas camadas", CELL_B),
      Paragraph("Pydantic valida formato/tipos na entrada; regras de negócio (unicidade, existência) são checadas no serviço.", CELL)],
     [Paragraph("Configuração por variável de ambiente", CELL_B),
      Paragraph("As URLs dos serviços dependentes são lidas de env vars (ALUNOS_URL, DISCIPLINAS_URL), com padrão local.", CELL)]],
    larguras=[52 * mm, 113 * mm]))

# 4. Estrutura padrão de cada serviço
story.append(h2("4. Estrutura padrão de cada serviço"))
story.append(body(
    "Todos os três serviços seguem a mesma separação de responsabilidades em três arquivos, o que "
    "torna o código previsível e fácil de manter:"))
story.append(bullets([
    "<b>models.py</b> — modelos Pydantic (Base, Create, Update e o modelo de resposta com id) e as regras de validação de formato.",
    "<b>database.py</b> — acesso ao SQLite: conexão (com row_factory por nome) e criação da tabela (init_db).",
    "<b>main.py</b> — a aplicação FastAPI, o CORS, o health-check em '/' e os endpoints CRUD.",
]))
story.append(body(
    "O banco é criado automaticamente na subida do serviço, via evento de <i>lifespan</i> do FastAPI "
    "que chama init_db(). A documentação automática (Swagger/OpenAPI) foi desativada "
    "(docs_url=None) para manter os serviços enxutos."))

# 5. Desenvolvimento dos serviços
story.append(h2("5. Desenvolvimento dos serviços"))

story.append(h3("5.1. Serviço de Alunos (porta 8001)"))
story.append(body(
    "Primeiro serviço implementado, serviu de molde para os demais. Expõe o CRUD completo de alunos. "
    "A validação de formato (nome, matrícula, e-mail válido via EmailStr, curso) é feita pelo "
    "Pydantic; a regra de negócio de <b>matrícula única</b> é garantida tanto no banco (coluna UNIQUE) "
    "quanto na aplicação, que responde 409 quando há duplicidade — inclusive no UPDATE, checando se a "
    "matrícula não pertence a outro aluno."))

story.append(h3("5.2. Serviço de Disciplinas (porta 8002)"))
story.append(body(
    "Mesma estrutura do serviço de Alunos, aplicada ao domínio de disciplinas. A validação inclui "
    "<b>carga horária positiva</b> e limitada (0 &lt; carga ≤ 600) e <b>código único</b>. Reaproveitar "
    "o padrão do primeiro serviço tornou esta etapa a mais rápida do desenvolvimento."))

story.append(h3("5.3. Serviço de Matrículas (porta 8003) — o núcleo distribuído"))
story.append(body(
    "É o serviço que demonstra a comunicação entre serviços. Antes de gravar uma matrícula, ele "
    "consulta via HTTP os serviços de Alunos e de Disciplinas para confirmar que ambos existem; só "
    "então grava (apenas os ids) no seu próprio banco. As consultas de leitura enriquecem a resposta "
    "com os dados completos, buscados em tempo real nos outros serviços. Funções auxiliares "
    "(buscar_aluno / buscar_disciplina) centralizam essas chamadas e o tratamento de falhas."))
story.append(code_block([
    "def buscar_aluno(aluno_id: int) -> dict:",
    "    try:",
    "        resp = httpx.get(f\"{ALUNOS_URL}/alunos/{aluno_id}\", timeout=5.0)",
    "    except httpx.RequestError:",
    "        raise HTTPException(503, \"Serviço de Alunos indisponível\")   # tolerância a falhas",
    "    if resp.status_code == 404:",
    "        raise HTTPException(400, f\"Aluno {aluno_id} não existe\")      # validação distribuída",
    "    return resp.json()",
]))

# 6. Modelo de dados
story.append(h2("6. Modelo de dados (esquemas SQLite)"))
story.append(body(
    "Cada serviço mantém uma única tabela em seu banco. Destaque para a tabela de matrículas, que "
    "guarda apenas as referências (ids) e impõe unicidade do par aluno/disciplina:"))
story.append(code_block([
    "-- alunos.db",
    "CREATE TABLE alunos (",
    "  id INTEGER PRIMARY KEY AUTOINCREMENT,",
    "  nome TEXT NOT NULL, matricula TEXT NOT NULL UNIQUE,",
    "  email TEXT NOT NULL, curso TEXT NOT NULL);",
    "",
    "-- disciplinas.db",
    "CREATE TABLE disciplinas (",
    "  id INTEGER PRIMARY KEY AUTOINCREMENT,",
    "  nome TEXT NOT NULL, codigo TEXT NOT NULL UNIQUE,",
    "  carga_horaria INTEGER NOT NULL, professor TEXT NOT NULL);",
    "",
    "-- matriculas.db  (apenas referencias por id)",
    "CREATE TABLE matriculas (",
    "  id INTEGER PRIMARY KEY AUTOINCREMENT,",
    "  aluno_id INTEGER NOT NULL, disciplina_id INTEGER NOT NULL,",
    "  UNIQUE (aluno_id, disciplina_id));",
]))

# 7. Comunicação entre serviços
story.append(h2("7. Comunicação entre serviços e tratamento de erros"))
story.append(body(
    "O fluxo de criação de uma matrícula concentra a lógica distribuída. Os códigos de status HTTP "
    "traduzem cada situação de forma clara para o cliente:"))
story.append(tabela(
    [["Situação", "Resposta"],
     [Paragraph("Aluno ou disciplina não existe (404 no serviço consultado)", CELL), Paragraph("400 Bad Request", CELL_B)],
     [Paragraph("Serviço dependente fora do ar (erro de conexão)", CELL), Paragraph("503 Service Unavailable", CELL_B)],
     [Paragraph("Resposta inesperada do serviço consultado", CELL), Paragraph("502 Bad Gateway", CELL_B)],
     [Paragraph("Aluno já matriculado na mesma disciplina", CELL), Paragraph("409 Conflict", CELL_B)],
     [Paragraph("Matrícula criada com sucesso", CELL), Paragraph("201 Created", CELL_B)]],
    larguras=[120 * mm, 45 * mm]))

# 8. Interface e automação
story.append(h2("8. Interface web e automação de execução"))
story.append(body(
    "Para facilitar a demonstração, desenvolveu-se uma interface web (SPA) que consome os três "
    "serviços diretamente do navegador — a regra de negócio permanece nos microsserviços. Para o "
    "navegador poder chamar as APIs, habilitou-se <b>CORS</b> nos serviços. A interface é entregue "
    "por um servidor estático da biblioteca padrão (http.server), com atendimento por threads "
    "(ThreadingHTTPServer) para não travar em conexões de <i>preconnect</i> do navegador."))
story.append(body(
    "O inicializador <b>iniciar.py</b> (e o atalho INICIAR.bat) sobe os três serviços e a interface "
    "com um único comando, aguarda cada porta responder (health-check) e abre o navegador. Ele usa o "
    "mesmo interpretador Python que o executou e não depende de PowerShell nem de política de "
    "execução — evitando um obstáculo comum no Windows."))

# 9. Desafios e soluções
story.append(h2("9. Desafios técnicos e soluções"))
story.append(tabela(
    [["Desafio", "Solução adotada"],
     [Paragraph("Python ausente na máquina", CELL_B),
      Paragraph("Instalação do Python 3.12 via winget antes de configurar as dependências.", CELL)],
     [Paragraph("Navegador bloqueado por CORS ao chamar as APIs", CELL_B),
      Paragraph("Middleware CORS habilitado nos três serviços (origens liberadas para a interface local).", CELL)],
     [Paragraph("Interface travando em conexões ociosas", CELL_B),
      Paragraph("Troca do servidor simples por ThreadingHTTPServer, atendendo requisições em paralelo.", CELL)],
     [Paragraph("Execução no Windows sem depender do PowerShell", CELL_B),
      Paragraph("Inicializador em Python puro (iniciar.py) + atalho INICIAR.bat de duplo-clique.", CELL)],
     [Paragraph("Consistência de acentuação (UTF-8) nos dados", CELL_B),
      Paragraph("Padronização em UTF-8 na gravação/leitura e nas exportações dos dados.", CELL)],
     [Paragraph("Falha de um serviço derrubando o fluxo", CELL_B),
      Paragraph("Tratamento explícito de erros de conexão em Matrículas, respondendo 503 em vez de quebrar.", CELL)]],
    larguras=[62 * mm, 103 * mm]))

# 10. Testes
story.append(h2("10. Verificação e testes"))
story.append(body(
    "Com os três serviços no ar, o sistema foi exercitado via requisições HTTP, cobrindo CRUD, "
    "validação de dados e — principalmente — a comunicação distribuída. Todos os comportamentos "
    "esperados foram confirmados:"))
story.append(bullets([
    "Health-check das portas 8001, 8002 e 8003 respondendo 'online'.",
    "CRUD completo de Alunos e Disciplinas (criar, ler, atualizar, remover).",
    "Validação rejeitando e-mail inválido (422) e duplicidades (409).",
    "Criação de matrícula validando aluno e disciplina via HTTP (201) e enriquecendo a resposta.",
    "Validação distribuída: matrícula com aluno inexistente rejeitada (400).",
    "Consultas enriquecidas (matrícula detalhada e disciplinas do aluno) via HTTP.",
]))

# 11. Trabalhos futuros
story.append(h2("11. Possíveis evoluções"))
story.append(bullets([
    "Conteinerização com Docker/Docker Compose (as URLs já são configuráveis por env var).",
    "Autenticação/autorização entre serviços e no acesso às APIs.",
    "Cache das consultas entre serviços e reintento (retry) com backoff.",
    "Testes automatizados (pytest) e um pipeline de integração contínua.",
    "Troca do SQLite por um banco cliente-servidor caso haja concorrência maior.",
]))

# 12. Conclusão
story.append(h2("12. Conclusão"))
story.append(body(
    "O desenvolvimento cumpriu o objetivo de materializar os conceitos de Sistemas Distribuídos em um "
    "sistema funcional: três microsserviços independentes, cada um com API REST e banco próprios, "
    "comunicando-se por HTTP. A padronização da estrutura interna acelerou a construção, o serviço de "
    "Matrículas demonstrou a comunicação e a validação distribuídas, e os desafios de ambiente "
    "(instalação, CORS, execução no Windows) foram resolvidos com escolhas simples e portáveis. O "
    "resultado é um projeto executável com um único comando e verificável de ponta a ponta."))


def build():
    doc = SimpleDocTemplate(
        "Relatorio_Desenvolvimento_Sistema_Academico_Distribuido.pdf",
        pagesize=A4,
        leftMargin=22 * mm, rightMargin=22 * mm,
        topMargin=20 * mm, bottomMargin=20 * mm,
        title="Relatorio de Desenvolvimento - Sistema Academico Distribuido",
    )
    doc.build(story)
    print("PDF de desenvolvimento gerado com sucesso.")


if __name__ == "__main__":
    build()
