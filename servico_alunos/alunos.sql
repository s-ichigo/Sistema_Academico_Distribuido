-- Dump SQL do banco alunos.db (gerado a partir do SQLite)
-- Reproduz a estrutura (CREATE) e os dados (INSERT) do banco.

BEGIN TRANSACTION;
CREATE TABLE alunos (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                nome      TEXT    NOT NULL,
                matricula TEXT    NOT NULL UNIQUE,
                email     TEXT    NOT NULL,
                curso     TEXT    NOT NULL
            );
INSERT INTO "alunos" VALUES(1,'Maria Silva','2021001','maria@ufopa.edu.br','Sistemas de Informacao');
INSERT INTO "alunos" VALUES(6,'Marcilene Castro Sarubi','2021003','marcilenecastro@gmail.com','Sistemas de Informação');
DELETE FROM "sqlite_sequence";
INSERT INTO "sqlite_sequence" VALUES('alunos',7);
COMMIT;
