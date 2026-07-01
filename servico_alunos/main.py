"""
Serviço de Alunos — API REST (FastAPI)

Microsserviço independente responsável pelo CRUD de alunos.
Possui banco de dados próprio (SQLite) e roda na porta 8001.

Executar:
    uvicorn main:app --reload --port 8001
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware

import database
from models import Aluno, AlunoCreate, AlunoUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Inicializa o banco de dados (cria a tabela) quando o serviço sobe.
    database.init_db()
    yield


app = FastAPI(
    title="Serviço de Alunos",
    description="Microsserviço de gerenciamento de Alunos (CRUD) — Sistema Acadêmico Distribuído",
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
    """Verificação simples de que o serviço está no ar."""
    return {"servico": "alunos", "status": "online"}


@app.get("/alunos", response_model=list[Aluno], tags=["alunos"])
def listar_alunos():
    """Lista todos os alunos cadastrados (READ)."""
    conn = database.get_connection()
    try:
        rows = conn.execute("SELECT * FROM alunos ORDER BY id").fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


@app.get("/alunos/{aluno_id}", response_model=Aluno, tags=["alunos"])
def obter_aluno(aluno_id: int):
    """Obtém um aluno específico pelo id (READ)."""
    conn = database.get_connection()
    try:
        row = conn.execute("SELECT * FROM alunos WHERE id = ?", (aluno_id,)).fetchone()
        if row is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aluno não encontrado")
        return dict(row)
    finally:
        conn.close()


@app.post("/alunos", response_model=Aluno, status_code=status.HTTP_201_CREATED, tags=["alunos"])
def criar_aluno(aluno: AlunoCreate):
    """Cria um novo aluno (CREATE)."""
    conn = database.get_connection()
    try:
        # Validação de regra de negócio: matrícula não pode se repetir.
        existe = conn.execute(
            "SELECT 1 FROM alunos WHERE matricula = ?", (aluno.matricula,)
        ).fetchone()
        if existe:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Já existe um aluno com esta matrícula",
            )

        cursor = conn.execute(
            "INSERT INTO alunos (nome, matricula, email, curso) VALUES (?, ?, ?, ?)",
            (aluno.nome, aluno.matricula, str(aluno.email), aluno.curso),
        )
        conn.commit()
        novo_id = cursor.lastrowid
        row = conn.execute("SELECT * FROM alunos WHERE id = ?", (novo_id,)).fetchone()
        return dict(row)
    finally:
        conn.close()


@app.put("/alunos/{aluno_id}", response_model=Aluno, tags=["alunos"])
def atualizar_aluno(aluno_id: int, aluno: AlunoUpdate):
    """Atualiza um aluno existente (UPDATE)."""
    conn = database.get_connection()
    try:
        existe = conn.execute("SELECT 1 FROM alunos WHERE id = ?", (aluno_id,)).fetchone()
        if existe is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aluno não encontrado")

        # Garante que a nova matrícula não pertença a outro aluno.
        conflito = conn.execute(
            "SELECT 1 FROM alunos WHERE matricula = ? AND id <> ?",
            (aluno.matricula, aluno_id),
        ).fetchone()
        if conflito:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Já existe outro aluno com esta matrícula",
            )

        conn.execute(
            "UPDATE alunos SET nome = ?, matricula = ?, email = ?, curso = ? WHERE id = ?",
            (aluno.nome, aluno.matricula, str(aluno.email), aluno.curso, aluno_id),
        )
        conn.commit()
        row = conn.execute("SELECT * FROM alunos WHERE id = ?", (aluno_id,)).fetchone()
        return dict(row)
    finally:
        conn.close()


@app.delete("/alunos/{aluno_id}", status_code=status.HTTP_200_OK, tags=["alunos"])
def deletar_aluno(aluno_id: int):
    """Remove um aluno (DELETE)."""
    conn = database.get_connection()
    try:
        existe = conn.execute("SELECT 1 FROM alunos WHERE id = ?", (aluno_id,)).fetchone()
        if existe is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Aluno não encontrado")
        conn.execute("DELETE FROM alunos WHERE id = ?", (aluno_id,))
        conn.commit()
        return {"mensagem": f"Aluno {aluno_id} removido com sucesso"}
    finally:
        conn.close()
