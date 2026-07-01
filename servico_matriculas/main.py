"""
Serviço de Matrículas — API REST (FastAPI)

Microsserviço independente responsável por matricular alunos em disciplinas.
É o serviço que DEMONSTRA a comunicação entre serviços: antes de gravar uma
matrícula, ele consulta via HTTP o Serviço de Alunos e o Serviço de Disciplinas
para validar que ambos existem. Também enriquece a resposta buscando os dados
completos nos outros serviços em tempo real.

Possui banco de dados próprio (SQLite) e roda na porta 8003.

Executar:
    uvicorn main:app --reload --port 8003
"""
import os
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

import database
from models import Matricula, MatriculaCreate, MatriculaDetalhada

# URLs dos outros microsserviços. Configuráveis por variável de ambiente
# (útil para Docker Compose), com padrão para execução local.
ALUNOS_URL = os.getenv("ALUNOS_URL", "http://localhost:8001")
DISCIPLINAS_URL = os.getenv("DISCIPLINAS_URL", "http://localhost:8002")

# Timeout para as chamadas HTTP entre serviços.
HTTP_TIMEOUT = 5.0


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.init_db()
    yield


app = FastAPI(
    title="Serviço de Matrículas",
    description=(
        "Microsserviço de Matrículas — Sistema Acadêmico Distribuído. "
        "Comunica-se via HTTP com os serviços de Alunos e Disciplinas."
    ),
    version="1.0.0",
    lifespan=lifespan,
    # Documentação automática (Swagger/OpenAPI) desativada.
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)

# Libera o acesso a partir da interface web (CORS).
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------------------------------- #
# Funções auxiliares de COMUNICAÇÃO ENTRE SERVIÇOS (via HTTP / httpx)
# --------------------------------------------------------------------------- #
def buscar_aluno(aluno_id: int) -> dict:
    """Consulta o Serviço de Alunos via HTTP. Retorna o aluno ou erro 404/503."""
    try:
        resp = httpx.get(f"{ALUNOS_URL}/alunos/{aluno_id}", timeout=HTTP_TIMEOUT)
    except httpx.RequestError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Serviço de Alunos indisponível",
        )
    if resp.status_code == 404:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Aluno {aluno_id} não existe no Serviço de Alunos",
        )
    if resp.status_code != 200:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Resposta inesperada do Serviço de Alunos",
        )
    return resp.json()


def buscar_disciplina(disciplina_id: int) -> dict:
    """Consulta o Serviço de Disciplinas via HTTP. Retorna a disciplina ou erro 404/503."""
    try:
        resp = httpx.get(f"{DISCIPLINAS_URL}/disciplinas/{disciplina_id}", timeout=HTTP_TIMEOUT)
    except httpx.RequestError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Serviço de Disciplinas indisponível",
        )
    if resp.status_code == 404:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Disciplina {disciplina_id} não existe no Serviço de Disciplinas",
        )
    if resp.status_code != 200:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Resposta inesperada do Serviço de Disciplinas",
        )
    return resp.json()


# --------------------------------------------------------------------------- #
# Endpoints
# --------------------------------------------------------------------------- #
@app.get("/", tags=["health"])
def health_check():
    return {"servico": "matriculas", "status": "online"}


@app.get("/matriculas", response_model=list[Matricula], tags=["matriculas"])
def listar_matriculas():
    """Lista todas as matrículas (apenas referências por id) — READ."""
    conn = database.get_connection()
    try:
        rows = conn.execute("SELECT * FROM matriculas ORDER BY id").fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


@app.get("/matriculas/{matricula_id}", response_model=MatriculaDetalhada, tags=["matriculas"])
def obter_matricula(matricula_id: int):
    """
    Obtém uma matrícula com os dados COMPLETOS do aluno e da disciplina.
    Os dados são buscados em tempo real nos outros serviços (comunicação HTTP).
    """
    conn = database.get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM matriculas WHERE id = ?", (matricula_id,)
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Matrícula não encontrada")
    finally:
        conn.close()

    # Comunicação entre serviços para enriquecer a resposta.
    aluno = buscar_aluno(row["aluno_id"])
    disciplina = buscar_disciplina(row["disciplina_id"])
    return {"id": row["id"], "aluno": aluno, "disciplina": disciplina}


@app.post("/matriculas", response_model=MatriculaDetalhada, status_code=status.HTTP_201_CREATED, tags=["matriculas"])
def criar_matricula(matricula: MatriculaCreate):
    """
    Cria uma matrícula (CREATE).

    Fluxo de comunicação distribuída:
      1. Valida que o aluno existe -> chama o Serviço de Alunos.
      2. Valida que a disciplina existe -> chama o Serviço de Disciplinas.
      3. Só então grava a matrícula no banco próprio.
    """
    # 1 e 2: validação via HTTP nos outros microsserviços.
    aluno = buscar_aluno(matricula.aluno_id)
    disciplina = buscar_disciplina(matricula.disciplina_id)

    conn = database.get_connection()
    try:
        # Regra de negócio: o aluno não pode se matricular duas vezes na mesma disciplina.
        duplicada = conn.execute(
            "SELECT 1 FROM matriculas WHERE aluno_id = ? AND disciplina_id = ?",
            (matricula.aluno_id, matricula.disciplina_id),
        ).fetchone()
        if duplicada:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Aluno já está matriculado nesta disciplina",
            )

        cursor = conn.execute(
            "INSERT INTO matriculas (aluno_id, disciplina_id) VALUES (?, ?)",
            (matricula.aluno_id, matricula.disciplina_id),
        )
        conn.commit()
        nova_id = cursor.lastrowid
    finally:
        conn.close()

    return {"id": nova_id, "aluno": aluno, "disciplina": disciplina}


@app.delete("/matriculas/{matricula_id}", status_code=status.HTTP_200_OK, tags=["matriculas"])
def deletar_matricula(matricula_id: int):
    """Cancela (remove) uma matrícula (DELETE)."""
    conn = database.get_connection()
    try:
        existe = conn.execute(
            "SELECT 1 FROM matriculas WHERE id = ?", (matricula_id,)
        ).fetchone()
        if existe is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Matrícula não encontrada")
        conn.execute("DELETE FROM matriculas WHERE id = ?", (matricula_id,))
        conn.commit()
        return {"mensagem": f"Matrícula {matricula_id} cancelada com sucesso"}
    finally:
        conn.close()


@app.get("/alunos/{aluno_id}/matriculas", tags=["matriculas"])
def listar_matriculas_do_aluno(aluno_id: int):
    """
    Lista todas as disciplinas em que um aluno está matriculado.
    Valida o aluno via HTTP e enriquece cada item com os dados da disciplina.
    """
    aluno = buscar_aluno(aluno_id)  # valida existência via Serviço de Alunos

    conn = database.get_connection()
    try:
        rows = conn.execute(
            "SELECT * FROM matriculas WHERE aluno_id = ? ORDER BY id", (aluno_id,)
        ).fetchall()
    finally:
        conn.close()

    disciplinas = [buscar_disciplina(row["disciplina_id"]) for row in rows]
    return {"aluno": aluno, "total": len(disciplinas), "disciplinas": disciplinas}
