-- Oppgave 10: kun syntetiske forsoksdata. Kjor en gang.
CREATE TABLE oppslag (
    pamelding_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    emnekode TEXT NOT NULL,
    semester TEXT NOT NULL
);
INSERT INTO oppslag (pamelding_id, student_id, emnekode, semester)
SELECT n,
       ((n - 1) % 10000) + 1,
       CASE WHEN n % 100 = 0 THEN 'DAT100' ELSE 'PRO100' END,
       'H2026'
FROM generate_series(1, 100000) AS serie(n);
ANALYZE oppslag;
SELECT COUNT(*) AS antall_oppslagsrader FROM oppslag;
