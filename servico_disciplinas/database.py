"""
Camada de acesso ao banco de dados (SQLite) do Serviço de Disciplinas.

Banco próprio e independente: arquivo "disciplinas.db".
"""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "disciplinas.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Cria a tabela de disciplinas se ela ainda não existir."""
    conn = get_connection()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS disciplinas (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                nome        TEXT    NOT NULL,
                codigo      TEXT    NOT NULL UNIQUE,
                carga_horaria INTEGER NOT NULL,
                professor   TEXT    NOT NULL
            )
            """
        )
        conn.commit()
    finally:
        conn.close()
