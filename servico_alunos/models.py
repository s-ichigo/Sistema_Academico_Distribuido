"""
Modelos de dados (Pydantic) do Serviço de Alunos.

O Pydantic faz a validação básica dos dados de entrada automaticamente:
campos obrigatórios, tipos e formato de e-mail.
"""
from pydantic import BaseModel, EmailStr, Field


class AlunoBase(BaseModel):
    nome: str = Field(..., min_length=2, max_length=100, description="Nome completo do aluno")
    matricula: str = Field(..., min_length=3, max_length=20, description="Matrícula institucional única")
    email: EmailStr = Field(..., description="E-mail válido do aluno")
    curso: str = Field(..., min_length=2, max_length=100, description="Curso do aluno")


class AlunoCreate(AlunoBase):
    """Dados necessários para criar um aluno (sem id)."""
    pass


class AlunoUpdate(AlunoBase):
    """Dados para atualizar um aluno (substituição completa)."""
    pass


class Aluno(AlunoBase):
    """Aluno como retornado pela API (inclui o id gerado pelo banco)."""
    id: int
