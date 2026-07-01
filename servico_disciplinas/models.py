"""
Modelos de dados (Pydantic) do Serviço de Disciplinas.
"""
from pydantic import BaseModel, Field


class DisciplinaBase(BaseModel):
    nome: str = Field(..., min_length=2, max_length=100, description="Nome da disciplina")
    codigo: str = Field(..., min_length=2, max_length=20, description="Código único da disciplina")
    carga_horaria: int = Field(..., gt=0, le=600, description="Carga horária em horas (> 0)")
    professor: str = Field(..., min_length=2, max_length=100, description="Professor responsável")


class DisciplinaCreate(DisciplinaBase):
    pass


class DisciplinaUpdate(DisciplinaBase):
    pass


class Disciplina(DisciplinaBase):
    id: int
