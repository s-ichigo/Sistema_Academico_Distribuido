# -*- coding: utf-8 -*-
"""
Conteúdo textual (compartilhado) do Trabalho Final em padrão ABNT.
Usado tanto pelo gerador de PDF quanto pelo de Word (.docx), para que os dois
arquivos tenham exatamente o mesmo conteúdo.
"""

# --------------------------------------------------------------------------- #
# Dados da capa / folha de rosto (placeholders quando não informados)
INSTITUICAO = "UNIVERSIDADE FEDERAL DO OESTE DO PARÁ"
CURSO = "BACHARELADO EM SISTEMAS DE INFORMAÇÃO"
DISCIPLINA = "Sistemas Distribuídos"
TITULO = "SISTEMA ACADÊMICO DISTRIBUÍDO"
SUBTITULO = "uma aplicação baseada em arquitetura de microsserviços"
AUTOR = "[NOME DO AUTOR]"
ORIENTADOR = "[NOME DO(A) ORIENTADOR(A)]"
CIDADE = "[CIDADE] – PA"
ANO = "2026"

NATUREZA = (
    "Trabalho final apresentado à disciplina de {disc} do curso de {curso}, da {inst}, "
    "como requisito parcial para avaliação, sob orientação do(a) {orient}."
).format(disc=DISCIPLINA, curso="Bacharelado em Sistemas de Informação",
         inst="Universidade Federal do Oeste do Pará", orient=ORIENTADOR)

# --------------------------------------------------------------------------- #
RESUMO = (
    "Este trabalho apresenta o desenvolvimento de um sistema acadêmico baseado em arquitetura "
    "de microsserviços, com o objetivo de demonstrar, na prática, os principais conceitos de "
    "Sistemas Distribuídos. O sistema é composto por três serviços independentes — Alunos, "
    "Disciplinas e Matrículas —, cada um executando em seu próprio processo, expondo uma API REST "
    "e mantendo um banco de dados exclusivo, segundo o padrão <i>Database per Service</i>. A "
    "comunicação entre os serviços ocorre exclusivamente por mensagens HTTP: o serviço de "
    "Matrículas consulta, em tempo real, os serviços de Alunos e Disciplinas para validar e "
    "enriquecer seus dados, caracterizando o acoplamento fraco típico desse estilo arquitetural. "
    "A implementação utilizou Python, FastAPI, Uvicorn, SQLite e HTTPX, além de uma interface web "
    "para consumo das APIs. Os testes realizados confirmaram o funcionamento das operações CRUD, "
    "da validação de dados e, sobretudo, da comunicação e da validação distribuídas, incluindo o "
    "tratamento de falhas quando um serviço dependente está indisponível. Conclui-se que a "
    "arquitetura de microsserviços atende plenamente aos requisitos propostos e evidencia os "
    "princípios de independência, isolamento de dados e cooperação por rede."
)
PALAVRAS_CHAVE = "Sistemas Distribuídos. Microsserviços. API REST. FastAPI. Comunicação entre serviços."

ABSTRACT = (
    "This work presents the development of an academic system based on a microservices "
    "architecture, aiming to demonstrate, in practice, the main concepts of Distributed Systems. "
    "The system comprises three independent services — Students, Courses and Enrollments — each "
    "running in its own process, exposing a REST API and keeping an exclusive database, following "
    "the Database per Service pattern. Communication between services occurs exclusively through "
    "HTTP messages: the Enrollment service queries the Student and Course services in real time to "
    "validate and enrich its data, characterizing the loose coupling typical of this architectural "
    "style. The implementation used Python, FastAPI, Uvicorn, SQLite and HTTPX, along with a web "
    "interface for consuming the APIs. The tests confirmed the correct operation of CRUD, data "
    "validation and, above all, distributed communication and validation, including fault handling "
    "when a dependent service is unavailable. It is concluded that the microservices architecture "
    "fully meets the proposed requirements and highlights the principles of independence, data "
    "isolation and cooperation over the network."
)
KEYWORDS = "Distributed Systems. Microservices. REST API. FastAPI. Inter-service communication."

# --------------------------------------------------------------------------- #
# Seções textuais. Cada seção: (numero, titulo, [paragrafos]) e subsecoes.
# Estruturado como lista de blocos para os dois geradores percorrerem.

INTRODUCAO = [
    "Os Sistemas Distribuídos estão presentes na maior parte das aplicações modernas, de serviços "
    "de streaming a plataformas de comércio eletrônico. Em vez de concentrar toda a lógica em um "
    "único programa (arquitetura monolítica), esses sistemas dividem as responsabilidades em "
    "componentes autônomos que cooperam por meio de uma rede de computadores. Esse modelo traz "
    "benefícios de escalabilidade, disponibilidade e manutenção, ao custo de novos desafios de "
    "comunicação, consistência e tolerância a falhas.",

    "Entre os estilos arquiteturais que materializam esses conceitos, destaca-se a arquitetura de "
    "microsserviços, na qual a aplicação é estruturada como um conjunto de serviços pequenos e "
    "independentes, cada um responsável por um domínio de negócio específico e dono dos seus "
    "próprios dados. A comunicação entre eles costuma ocorrer por meio de APIs REST sobre HTTP, "
    "promovendo baixo acoplamento e permitindo que cada serviço evolua de forma isolada.",

    "Diante desse contexto, o presente trabalho tem como <b>objetivo geral</b> desenvolver uma "
    "aplicação baseada em microsserviços que demonstre, de forma concreta, os principais conceitos "
    "de Sistemas Distribuídos. Como <b>objetivos específicos</b>, pretende-se: (i) implementar três "
    "serviços independentes, cada um com API REST e banco de dados próprios; (ii) estabelecer a "
    "comunicação entre serviços via HTTP; (iii) aplicar validação de dados e regras de negócio; e "
    "(iv) verificar o funcionamento do sistema, incluindo o comportamento diante de falhas.",

    "A escolha de um Sistema Acadêmico como tema justifica-se por ser um domínio familiar e de "
    "fácil compreensão, no qual as relações entre as entidades (alunos, disciplinas e matrículas) "
    "tornam evidente a necessidade de comunicação entre os serviços. O restante deste documento "
    "está organizado da seguinte forma: a Seção 2 apresenta o referencial teórico; a Seção 3 "
    "descreve a metodologia; a Seção 4 detalha o desenvolvimento; a Seção 5 discute os resultados "
    "e os testes; e a Seção 6 traz as considerações finais.",
]

REF_SD = [
    "Segundo Coulouris et al. (2013), um sistema distribuído é aquele no qual componentes "
    "localizados em computadores interligados em rede se comunicam e coordenam suas ações apenas "
    "pela troca de mensagens. Tanenbaum e Van Steen (2007) complementam essa definição destacando "
    "que, para o usuário, o conjunto deve se apresentar como um sistema único e coerente, ainda que "
    "internamente seja formado por partes autônomas.",

    "Dessas definições derivam características fundamentais como a independência dos componentes, a "
    "ausência de um relógio global, a possibilidade de falhas parciais e a necessidade de "
    "transparência. Neste trabalho, dá-se ênfase à comunicação por mensagens e à tolerância a "
    "falhas parciais, situações em que um componente pode estar indisponível sem que todo o sistema "
    "deixe de funcionar.",
]

REF_MS = [
    "A arquitetura de microsserviços, conforme descrita por Fowler e Lewis (2014) e aprofundada por "
    "Newman (2021), consiste em desenvolver uma aplicação como um conjunto de pequenos serviços, "
    "cada um executando em seu próprio processo e comunicando-se por mecanismos leves, geralmente "
    "APIs HTTP. Cada serviço é organizado em torno de uma capacidade de negócio e pode ser "
    "implantado de forma independente.",

    "Um princípio central desse estilo é o <i>Database per Service</i>: cada serviço é dono "
    "exclusivo dos seus dados e não acessa diretamente o banco de outro serviço (RICHARDSON, 2018). "
    "Quando um serviço precisa de informações de outro, ele as solicita por meio da API pública "
    "desse serviço. Esse isolamento reduz o acoplamento, mas exige uma estratégia explícita de "
    "comunicação entre serviços, adotada neste projeto.",
]

REF_REST = [
    "REST (Representational State Transfer) é um estilo arquitetural definido por Fielding (2000) "
    "para sistemas distribuídos baseados na web. Uma API REST expõe recursos identificados por URLs "
    "e manipulados por meio dos métodos HTTP — principalmente GET, POST, PUT e DELETE —, "
    "correspondendo às operações de leitura, criação, atualização e remoção (CRUD).",

    "A comunicação entre os serviços deste trabalho segue esse modelo: cada serviço publica seus "
    "recursos como uma API REST, e o serviço de Matrículas atua também como cliente HTTP dos "
    "demais, consumindo suas APIs para validar e compor respostas. Os códigos de status HTTP são "
    "utilizados para comunicar, de maneira padronizada, o resultado de cada operação.",
]

METODOLOGIA = [
    "Quanto à natureza, este trabalho caracteriza-se como uma pesquisa aplicada de caráter "
    "prático-experimental, cujo produto é um protótipo funcional de software. O desenvolvimento "
    "seguiu uma abordagem incremental: os serviços foram construídos um a um, iniciando pelos "
    "serviços autônomos (Alunos e Disciplinas) e finalizando pelo serviço dependente (Matrículas), "
    "no qual se concentra a comunicação distribuída.",

    "O ambiente de desenvolvimento foi configurado a partir de uma máquina com sistema operacional "
    "Windows, na qual se instalou o interpretador Python 3.12 e as dependências do projeto. As "
    "tecnologias empregadas e seus papéis estão resumidos no Quadro 1.",

    # marcador de tabela: METODOLOGIA_TABELA
    "@TABELA_TECNOLOGIAS@",

    "Ao final da implementação, o sistema foi exercitado por meio de requisições HTTP às APIs, "
    "cobrindo as operações CRUD, a validação de dados e a comunicação entre serviços, de modo a "
    "verificar se o comportamento observado correspondia ao esperado.",
]

TABELA_TECNOLOGIAS = [
    ["Tecnologia", "Papel no projeto"],
    ["Python 3.12", "Linguagem de programação base"],
    ["FastAPI", "Framework para construção das APIs REST"],
    ["Uvicorn", "Servidor ASGI que executa cada serviço"],
    ["SQLite", "Sistema de banco de dados (um por serviço)"],
    ["HTTPX", "Cliente HTTP para a comunicação entre serviços"],
    ["Pydantic", "Modelagem e validação dos dados de entrada"],
    ["HTML, CSS e JavaScript", "Interface web para consumo das APIs"],
]

DES_VISAO = [
    "O sistema é composto por três microsserviços independentes, descritos no Quadro 2. Cada um "
    "executa em uma porta própria, expõe uma API REST e mantém um banco de dados SQLite exclusivo. "
    "O serviço de Matrículas não acessa os bancos dos demais: quando necessita de dados de um aluno "
    "ou de uma disciplina, ele os solicita via HTTP ao serviço responsável.",

    "@TABELA_SERVICOS@",
]

TABELA_SERVICOS = [
    ["Serviço", "Porta", "Responsabilidade", "Banco de dados"],
    ["Alunos", "8001", "CRUD de alunos e validação de dados", "alunos.db"],
    ["Disciplinas", "8002", "CRUD de disciplinas", "disciplinas.db"],
    ["Matrículas", "8003", "Matricula alunos; consome os outros serviços via HTTP", "matriculas.db"],
]

DES_ESTRUTURA = [
    "Para padronizar o código e facilitar a manutenção, todos os serviços seguem a mesma "
    "organização interna, dividida em três arquivos: <b>models.py</b>, que define os modelos de "
    "dados com Pydantic e as regras de validação de formato; <b>database.py</b>, responsável pelo "
    "acesso ao SQLite e pela criação automática da tabela; e <b>main.py</b>, que concentra a "
    "aplicação FastAPI, a verificação de saúde (<i>health-check</i>) e os endpoints CRUD. O banco "
    "é criado na inicialização do serviço, por meio do evento de <i>lifespan</i> do FastAPI.",
]

DES_ALUNOS = [
    "O serviço de Alunos foi o primeiro a ser implementado e serviu de modelo para os demais. Ele "
    "oferece o CRUD completo de alunos. A validação de formato — nome, matrícula, e-mail válido e "
    "curso — é realizada automaticamente pelo Pydantic. A regra de negócio de matrícula única é "
    "garantida em duas camadas: pela restrição UNIQUE no banco e pela verificação na aplicação, que "
    "responde com o código 409 (Conflict) em caso de duplicidade, inclusive na atualização.",
]

DES_DISCIPLINAS = [
    "O serviço de Disciplinas reaproveita a mesma estrutura, aplicada ao seu domínio. A validação "
    "inclui a carga horária positiva e limitada (0 &lt; carga ≤ 600) e o código único da "
    "disciplina. Por reutilizar o padrão já consolidado no serviço de Alunos, esta foi a etapa mais "
    "ágil do desenvolvimento.",
]

DES_MATRICULAS = [
    "O serviço de Matrículas é o núcleo distribuído do sistema, pois é nele que a comunicação entre "
    "serviços se manifesta. Antes de gravar uma matrícula, ele valida a existência do aluno e da "
    "disciplina consultando, via HTTP, os serviços correspondentes; somente após ambas as "
    "confirmações a matrícula é persistida — armazenando apenas as referências (identificadores). "
    "Nas operações de leitura, a resposta é enriquecida com os dados completos, obtidos em tempo "
    "real dos outros serviços.",

    "As chamadas externas são centralizadas em funções auxiliares que também tratam as falhas. "
    "Caso o serviço consultado esteja indisponível, o serviço de Matrículas responde com 503 "
    "(Service Unavailable) em vez de interromper sua execução, implementando uma forma básica de "
    "tolerância a falhas parciais. O trecho a seguir ilustra essa lógica.",

    "@CODIGO_MATRICULA@",
]

CODIGO_MATRICULA = [
    "def buscar_aluno(aluno_id: int) -> dict:",
    "    try:",
    "        resp = httpx.get(f\"{ALUNOS_URL}/alunos/{aluno_id}\", timeout=5.0)",
    "    except httpx.RequestError:",
    "        raise HTTPException(503, \"Servico de Alunos indisponivel\")",
    "    if resp.status_code == 404:",
    "        raise HTTPException(400, f\"Aluno {aluno_id} nao existe\")",
    "    return resp.json()",
]

DES_DADOS = [
    "Cada serviço mantém uma única tabela em seu banco. Destaca-se a tabela de matrículas, que "
    "guarda apenas as referências ao aluno e à disciplina e impõe a unicidade do par, impedindo que "
    "um mesmo aluno seja matriculado duas vezes na mesma disciplina.",

    "@CODIGO_SQL@",
]

CODIGO_SQL = [
    "-- alunos.db",
    "CREATE TABLE alunos (",
    "  id INTEGER PRIMARY KEY AUTOINCREMENT,",
    "  nome TEXT NOT NULL, matricula TEXT NOT NULL UNIQUE,",
    "  email TEXT NOT NULL, curso TEXT NOT NULL);",
    "",
    "-- matriculas.db (apenas referencias por id)",
    "CREATE TABLE matriculas (",
    "  id INTEGER PRIMARY KEY AUTOINCREMENT,",
    "  aluno_id INTEGER NOT NULL, disciplina_id INTEGER NOT NULL,",
    "  UNIQUE (aluno_id, disciplina_id));",
]

DES_INTERFACE = [
    "Para facilitar a demonstração, desenvolveu-se uma interface web (aplicação de página única) "
    "que consome os três serviços diretamente do navegador, do mesmo modo que qualquer outro "
    "cliente HTTP. Toda a regra de negócio permanece nos microsserviços. Para permitir o acesso a "
    "partir do navegador, habilitou-se o mecanismo de CORS nos serviços. A interface é entregue por "
    "um servidor estático simples, e um inicializador em Python sobe os três serviços e a interface "
    "com um único comando, aguardando cada porta responder antes de abrir o navegador.",
]

RESULTADOS = [
    "O sistema foi executado com os três serviços simultaneamente no ar e exercitado por meio de "
    "requisições HTTP. O Quadro 3 apresenta os principais endpoints implementados.",

    "@TABELA_ENDPOINTS@",

    "A comunicação entre serviços foi verificada na criação de matrículas. Os códigos de status "
    "HTTP retornados traduzem cada situação de forma padronizada, conforme o Quadro 4.",

    "@TABELA_STATUS@",

    "Os testes confirmaram: o funcionamento do CRUD nos três serviços; a rejeição de dados "
    "inválidos (por exemplo, e-mail malformado, com retorno 422) e de duplicidades (409); a criação "
    "de matrículas com validação distribuída (retorno 201 e resposta enriquecida); o bloqueio de "
    "matrículas com aluno ou disciplina inexistentes (400); e o tratamento de indisponibilidade de "
    "um serviço dependente (503). Dessa forma, todos os requisitos obrigatórios do trabalho foram "
    "atendidos.",
]

TABELA_ENDPOINTS = [
    ["Serviço", "Método", "Rota", "Função"],
    ["Alunos", "GET/POST/PUT/DELETE", "/alunos[/{id}]", "CRUD de alunos"],
    ["Disciplinas", "GET/POST/PUT/DELETE", "/disciplinas[/{id}]", "CRUD de disciplinas"],
    ["Matrículas", "POST", "/matriculas", "Criar (valida via HTTP)"],
    ["Matrículas", "GET", "/matriculas/{id}", "Detalhar (dados via HTTP)"],
    ["Matrículas", "GET", "/alunos/{id}/matriculas", "Disciplinas do aluno (via HTTP)"],
    ["Matrículas", "DELETE", "/matriculas/{id}", "Cancelar matrícula"],
]

TABELA_STATUS = [
    ["Situação", "Código HTTP"],
    ["Aluno ou disciplina inexistente", "400 Bad Request"],
    ["Serviço dependente indisponível", "503 Service Unavailable"],
    ["Aluno já matriculado na disciplina", "409 Conflict"],
    ["Matrícula criada com sucesso", "201 Created"],
]

CONCLUSAO = [
    "Este trabalho apresentou o desenvolvimento de um sistema acadêmico baseado em arquitetura de "
    "microsserviços, cumprindo o objetivo de demonstrar, na prática, os conceitos de Sistemas "
    "Distribuídos. Os três serviços foram implementados de forma independente, cada um com API REST "
    "e banco de dados próprios, e a comunicação entre eles foi realizada exclusivamente por "
    "mensagens HTTP.",

    "O serviço de Matrículas evidenciou os pontos centrais do estilo arquitetural: a validação "
    "distribuída, o enriquecimento de dados em tempo real e o tratamento de falhas parciais. A "
    "padronização da estrutura interna dos serviços mostrou-se uma decisão acertada, acelerando o "
    "desenvolvimento e favorecendo a manutenção.",

    "Como trabalhos futuros, sugere-se a conteinerização dos serviços com Docker e Docker Compose "
    "(as URLs já são configuráveis por variável de ambiente), a inclusão de autenticação, a adoção "
    "de mecanismos de cache e de reenvio (retry) nas chamadas entre serviços e a criação de testes "
    "automatizados com integração contínua. Tais melhorias aproximariam o protótipo de um sistema "
    "de produção, sem alterar os princípios distribuídos aqui demonstrados.",
]

REFERENCIAS = [
    "COULOURIS, G.; DOLLIMORE, J.; KINDBERG, T.; BLAIR, G. Sistemas Distribuídos: conceitos e "
    "projeto. 5. ed. Porto Alegre: Bookman, 2013.",

    "FIELDING, R. T. Architectural Styles and the Design of Network-based Software Architectures. "
    "2000. Tese (Doutorado em Ciência da Computação) — University of California, Irvine, 2000.",

    "FOWLER, M.; LEWIS, J. Microservices. 2014. Disponível em: "
    "https://martinfowler.com/articles/microservices.html. Acesso em: 30 jun. 2026.",

    "NEWMAN, S. Building Microservices: designing fine-grained systems. 2. ed. Sebastopol: "
    "O’Reilly Media, 2021.",

    "RICHARDSON, C. Microservices Patterns: with examples in Java. Shelter Island: Manning "
    "Publications, 2018.",

    "TANENBAUM, A. S.; VAN STEEN, M. Sistemas Distribuídos: princípios e paradigmas. 2. ed. São "
    "Paulo: Pearson Prentice Hall, 2007.",

    "TIANGOLO, S. FastAPI Documentation. Disponível em: https://fastapi.tiangolo.com. Acesso em: "
    "30 jun. 2026.",
]

# --------------------------------------------------------------------------- #
# Estrutura das seções (para os geradores percorrerem em ordem).
# Cada item: ("SEC"|"SUB", numero, titulo, paragrafos)
ESTRUTURA = [
    ("SEC", "1", "INTRODUÇÃO", INTRODUCAO),
    ("SEC", "2", "REFERENCIAL TEÓRICO", []),
    ("SUB", "2.1", "Sistemas distribuídos", REF_SD),
    ("SUB", "2.2", "Arquitetura de microsserviços", REF_MS),
    ("SUB", "2.3", "APIs REST e comunicação HTTP", REF_REST),
    ("SEC", "3", "METODOLOGIA", METODOLOGIA),
    ("SEC", "4", "DESENVOLVIMENTO", []),
    ("SUB", "4.1", "Visão geral da arquitetura", DES_VISAO),
    ("SUB", "4.2", "Estrutura padrão dos serviços", DES_ESTRUTURA),
    ("SUB", "4.3", "Serviço de Alunos", DES_ALUNOS),
    ("SUB", "4.4", "Serviço de Disciplinas", DES_DISCIPLINAS),
    ("SUB", "4.5", "Serviço de Matrículas e a comunicação distribuída", DES_MATRICULAS),
    ("SUB", "4.6", "Modelo de dados", DES_DADOS),
    ("SUB", "4.7", "Interface web e automação da execução", DES_INTERFACE),
    ("SEC", "5", "RESULTADOS E TESTES", RESULTADOS),
    ("SEC", "6", "CONSIDERAÇÕES FINAIS", CONCLUSAO),
]

# Mapa de marcadores -> tabelas/códigos
TABELAS = {
    "@TABELA_TECNOLOGIAS@": ("tabela", "Quadro 1 – Tecnologias utilizadas", TABELA_TECNOLOGIAS),
    "@TABELA_SERVICOS@": ("tabela", "Quadro 2 – Microsserviços do sistema", TABELA_SERVICOS),
    "@TABELA_ENDPOINTS@": ("tabela", "Quadro 3 – Principais endpoints", TABELA_ENDPOINTS),
    "@TABELA_STATUS@": ("tabela", "Quadro 4 – Situações e códigos HTTP", TABELA_STATUS),
    "@CODIGO_MATRICULA@": ("codigo", "Código 1 – Consulta a outro serviço via HTTP", CODIGO_MATRICULA),
    "@CODIGO_SQL@": ("codigo", "Código 2 – Esquemas das tabelas (SQLite)", CODIGO_SQL),
}
