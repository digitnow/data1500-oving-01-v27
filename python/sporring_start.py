"""Oppgave 7: ferdigstill hent_studenter. Kjor: python python/sporring.py DAT100 H2026.
Kopier denne filen til sporring.py. Bruk %s og separat parametertuppel.
"""
import argparse
from db import connect


def hent_studenter(conn, emnekode, semester):
    # TODO: bruk JOIN mellom student og pamelding, filtrer begge parametrene,
    # og sorter etter student_id. Returner liste av (student_id, navn).
    # Monster: cur.execute(sql, (emnekode, semester)), der sql har to %s.
    raise NotImplementedError('Skriv din parameteriserte SELECT her.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('emnekode')
    parser.add_argument('semester')
    args = parser.parse_args()
    with connect() as conn:
        for student_id, navn in hent_studenter(conn, args.emnekode, args.semester):
            print(student_id, navn)


if __name__ == '__main__':
    main()
