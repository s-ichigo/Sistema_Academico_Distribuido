"""
Modelos de dados (Pydantic) do Serviço de Matrículas.
"""
from pydantic import BaseModel, Field


class MatriculaCreate(BaseModel):
    aluno_id: int = Field(..., gt=0, description="ID do aluno (validado no Serviço de Alunos)")
    disciplina_id: int = Field(..., gt=0, description="ID da disciplina (validado no Serviço de Disciplinas)")


class Matricula(BaseModel):
    """Matrícula como armazenada (apenas referências por id)."""
    id: int
    aluno_id: int
    disciplina_id: int


class MatriculaDetalhada(BaseModel):
    """
    Matrícula enriquecida com os dados completos do aluno e da disciplina,
    obtidos em tempo real via HTTP a partir dos outros microsserviços.
    """
    id: int
    aluno: dict
    disciplina: dict
