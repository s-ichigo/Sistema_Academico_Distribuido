"""
Serviço de Disciplinas — API REST (FastAPI)

Microsserviço independente responsável pelo CRUD de disciplinas.
Possui banco de dados próprio (SQLite) e roda na porta 8002.

Executar:
    uvicorn main:app --reload --port 8002
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

import database
from models import Disciplina, DisciplinaCreate, DisciplinaUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.init_db()
    yield


app = FastAPI(
    title="Serviço de Disciplinas",
    description="Microsserviço de gerenciamento de Disciplinas (CRUD) — Sistema Acadêmico Distribuído",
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


@app.get("/", tags=["health"])
def health_check():
    return {"servico": "disciplinas", "status": "online"}


@app.get("/disciplinas", response_model=list[Disciplina], tags=["disciplinas"])
def listar_disciplinas():
    """Lista todas as disciplinas (READ)."""
    conn = database.get_connection()
    try:
        rows = conn.execute("SELECT * FROM disciplinas ORDER BY id").fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


@app.get("/disciplinas/{disciplina_id}", response_model=Disciplina, tags=["disciplinas"])
def obter_disciplina(disciplina_id: int):
    """Obtém uma disciplina pelo id (READ)."""
    conn = database.get_connection()
    try:
        row = conn.execute(
            "SELECT * FROM disciplinas WHERE id = ?", (disciplina_id,)
        ).fetchone()
        if row is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Disciplina não encontrada")
        return dict(row)
    finally:
        conn.close()


@app.post("/disciplinas", response_model=Disciplina, status_code=status.HTTP_201_CREATED, tags=["disciplinas"])
def criar_disciplina(disciplina: DisciplinaCreate):
    """Cria uma nova disciplina (CREATE)."""
    conn = database.get_connection()
    try:
        existe = conn.execute(
            "SELECT 1 FROM disciplinas WHERE codigo = ?", (disciplina.codigo,)
        ).fetchone()
        if existe:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Já existe uma disciplina com este código",
            )

        cursor = conn.execute(
            "INSERT INTO disciplinas (nome, codigo, carga_horaria, professor) VALUES (?, ?, ?, ?)",
            (disciplina.nome, disciplina.codigo, disciplina.carga_horaria, disciplina.professor),
        )
        conn.commit()
        novo_id = cursor.lastrowid
        row = conn.execute("SELECT * FROM disciplinas WHERE id = ?", (novo_id,)).fetchone()
        return dict(row)
    finally:
        conn.close()


@app.put("/disciplinas/{disciplina_id}", response_model=Disciplina, tags=["disciplinas"])
def atualizar_disciplina(disciplina_id: int, disciplina: DisciplinaUpdate):
    """Atualiza uma disciplina existente (UPDATE)."""
    conn = database.get_connection()
    try:
        existe = conn.execute(
            "SELECT 1 FROM disciplinas WHERE id = ?", (disciplina_id,)
        ).fetchone()
        if existe is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Disciplina não encontrada")

        conflito = conn.execute(
            "SELECT 1 FROM disciplinas WHERE codigo = ? AND id <> ?",
            (disciplina.codigo, disciplina_id),
        ).fetchone()
        if conflito:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Já existe outra disciplina com este código",
            )

        conn.execute(
            "UPDATE disciplinas SET nome = ?, codigo = ?, carga_horaria = ?, professor = ? WHERE id = ?",
            (disciplina.nome, disciplina.codigo, disciplina.carga_horaria, disciplina.professor, disciplina_id),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM disciplinas WHERE id = ?", (disciplina_id,)).fetchone()
        return dict(row)
    finally:
        conn.close()


@app.delete("/disciplinas/{disciplina_id}", status_code=status.HTTP_200_OK, tags=["disciplinas"])
def deletar_disciplina(disciplina_id: int):
    """Remove uma disciplina (DELETE)."""
    conn = database.get_connection()
    try:
        existe = conn.execute(
            "SELECT 1 FROM disciplinas WHERE id = ?", (disciplina_id,)
        ).fetchone()
        if existe is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Disciplina não encontrada")
        conn.execute("DELETE FROM disciplinas WHERE id = ?", (disciplina_id,))
        conn.commit()
        return {"mensagem": f"Disciplina {disciplina_id} removida com sucesso"}
    finally:
        conn.close()
