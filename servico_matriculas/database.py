"""
Camada de acesso ao banco de dados (SQLite) do Serviço de Matrículas.

Banco próprio e independente: arquivo "matriculas.db".
Observação importante de arquitetura distribuída:
este serviço guarda APENAS os IDs do aluno e da disciplina (referências),
NÃO os dados completos. Os dados "donos" pertencem aos respectivos serviços.
"""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "matriculas.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Cria a tabela de matrículas se ela ainda não existir."""
    conn = get_connection()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS matriculas (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                aluno_id      INTEGER NOT NULL,
                disciplina_id INTEGER NOT NULL,
                UNIQUE (aluno_id, disciplina_id)
            )
            """
        )
        conn.commit()
    finally:
        conn.close()
