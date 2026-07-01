-- Dump SQL do banco matriculas.db (gerado a partir do SQLite)
-- Reproduz a estrutura (CREATE) e os dados (INSERT) do banco.

BEGIN TRANSACTION;
CREATE TABLE matriculas (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                aluno_id      INTEGER NOT NULL,
                disciplina_id INTEGER NOT NULL,
                UNIQUE (aluno_id, disciplina_id)
            );
INSERT INTO "matriculas" VALUES(1,1,1);
INSERT INTO "matriculas" VALUES(2,1,2);
INSERT INTO "matriculas" VALUES(3,2,1);
INSERT INTO "matriculas" VALUES(5,6,1);
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('matriculas',8);
COMMIT;
