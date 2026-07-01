"""
Camada de acesso ao banco de dados (SQLite) do Serviço de Alunos.

Cada microsserviço possui seu PRÓPRIO banco de dados, isolado dos demais.
Aqui o arquivo é "alunos.db", criado automaticamente na primeira execução.
"""
import sqlite3
from pathlib import Path

# O arquivo .db fica na mesma pasta deste serviço (banco próprio e independente).
DB_PATH = Path(__file__).parent / "alunos.db"


def get_connection() -> sqlite3.Connection:
    """Abre uma conexão com o SQLite. row_factory permite acessar colunas pelo nome."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Cria a tabela de alunos se ela ainda não existir."""
    conn = get_connection()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS alunos (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                nome      TEXT    NOT NULL,
                matricula TEXT    NOT NULL UNIQUE,
                email     TEXT    NOT NULL,
                curso     TEXT    NOT NULL
            )
            """
        )
        conn.commit()
    finally:
        conn.close()
