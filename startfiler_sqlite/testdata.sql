-- Kjor etter at skjema.sql har opprettet student, emne og pamelding.
-- Kjor bare en gang mot en ny database; alle data er fiktive.
PRAGMA foreign_keys = ON;
BEGIN;
INSERT INTO student (student_id, navn, epost) VALUES
    (1001, 'Sølvi Øst', 'solvi@example.no'),
    (1002, 'Amir Khan', 'amir@example.no'),
    (1003, 'Åse Berg', 'ase@example.no'),
    (1004, 'Oda Li', 'oda@example.no'),
    (1005, 'Chen Wu', 'chen@example.no'),
    (1006, 'Sølvi Øst', 'solvi2@example.no');
INSERT INTO emne (emnekode, emnenavn, faglaerer, kapasitet) VALUES
    ('DAT100', 'Introduksjon til databaser', 'Ada Lunde', 3),
    ('PRO100', 'Programmering', 'Lin Nygård', 4),
    ('NET100', 'Nettverk', 'Iman Sol', 2),
    ('HIS100', 'Teknologihistorie', 'Eva Holm', 2);
INSERT INTO pamelding (student_id, emnekode, semester) VALUES
    (1001, 'DAT100', 'H2026'),
    (1002, 'DAT100', 'H2026'),
    (1003, 'DAT100', 'H2026'),
    (1001, 'PRO100', 'H2026'),
    (1004, 'PRO100', 'H2026'),
    (1005, 'NET100', 'H2026'),
    (1002, 'DAT100', 'V2026'),
    (1006, 'PRO100', 'V2026');
COMMIT;
SELECT COUNT(*) AS antall_studenter FROM student;
SELECT COUNT(*) AS antall_emner FROM emne;
SELECT COUNT(*) AS antall_pameldinger FROM pamelding;
