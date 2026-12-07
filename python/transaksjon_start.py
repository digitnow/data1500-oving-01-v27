"""Oppgave 9: kopier til transaksjon.py og ferdigstill overfor.
Eksempel: python python/transaksjon.py 1001 DAT100 NET100 H2026 --test-rollback
Uten --test-rollback skal endringen lagres ved vellykket blokk.
"""
import argparse
import psycopg
from db import connect


class TestAvbrudd(Exception):
    pass


def overfor(conn, student_id, fra_emne, til_emne, semester, test_rollback=False):
    with conn.transaction():
        with conn.cursor() as cur:
            # TODO: parameterisert DELETE for riktig student, emne og semester.
            # Hvis cur.rowcount ikke er 1: raise ValueError(...).
            # TODO: parameterisert INSERT for den nye pameldingen.
            # Ikke legg COMMIT mellom DELETE og INSERT.
            raise NotImplementedError('Implementer begge endringene her.')
        if test_rollback:
            raise TestAvbrudd('Kontrollert testavbrudd etter begge endringene.')
    # Kontekstbehandleren committer ved normal avslutning, rollback ved unntak.


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('student_id', type=int)
    parser.add_argument('fra_emne')
    parser.add_argument('til_emne')
    parser.add_argument('semester')
    parser.add_argument('--test-rollback', action='store_true')
    args = parser.parse_args()
    with connect() as conn:
        try:
            overfor(conn, args.student_id, args.fra_emne, args.til_emne,
                    args.semester, args.test_rollback)
        except (TestAvbrudd, psycopg.Error, ValueError) as error:
            print('Avbrutt; transaksjonen er rullet tilbake:', error)
        else:
            print('Overforing lagret.')
        # Kontroller tilstanden ETTER at transaksjonsblokken er forlatt.
        with conn.cursor() as cur:
            cur.execute('SELECT emnekode, semester FROM pamelding '
                        'WHERE student_id = %s ORDER BY semester, emnekode',
                        (args.student_id,))
            print('Pameldinger:', cur.fetchall())


if __name__ == '__main__':
    main()
