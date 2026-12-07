"""Kjor fra labmappen: python python/kontroll.py"""
import sys
import psycopg
from db import connect


def main():
    try:
        with connect() as conn:
            with conn.cursor() as cur:
                cur.execute('SELECT version(), current_database(), current_user')
                version, database, user = cur.fetchone()
                print(version)
                print('Database:', database, '| Rolle:', user)
                cur.execute('SHOW server_encoding')
                print('Serverkoding:', cur.fetchone()[0])
                cur.execute('SELECT 1')
                assert cur.fetchone()[0] == 1
                print('SELECT 1: OK')
                try:
                    cur.execute('SELECT (SELECT count(*) FROM student), '
                                '(SELECT count(*) FROM emne), '
                                '(SELECT count(*) FROM pamelding)')
                except psycopg.errors.UndefinedTable:
                    print('Tabellene er ikke opprettet enna. Dette er normalt for oppgave 6.')
                else:
                    print('Studenter, emner, pameldinger:', cur.fetchone())
        return 0
    except (psycopg.Error, ValueError) as error:
        print('Tilkobling/kontroll feilet:', error, file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
