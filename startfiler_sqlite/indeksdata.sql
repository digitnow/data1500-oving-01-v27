-- Oppgave 10: separat forsokstabell med 100 000 syntetiske rader.
-- Kjor en gang. For omstart: DROP TABLE oppslag; og kjor filen pa nytt.
-- Ingen kobling til student-tabellen og ingen reelle persondata.
CREATE TABLE oppslag (
    pamelding_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    emnekode TEXT NOT NULL,
    semester TEXT NOT NULL
);
WITH RECURSIVE nummer(n) AS (
    SELECT 1
    UNION ALL
    SELECT n + 1 FROM nummer WHERE n < 100000
)
INSERT INTO oppslag (pamelding_id, student_id, emnekode, semester)
SELECT n,
       ((n - 1) % 10000) + 1,
       CASE WHEN n % 100 = 0 THEN 'DAT100' ELSE 'PRO100' END,
       'H2026'
FROM nummer;
SELECT COUNT(*) AS antall_oppslagsrader FROM oppslag;
