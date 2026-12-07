#!/usr/bin/env python3
"""Kjor SQLite-setninger fra en UTF-8-fil. Bruk: python3 sql_lab.py lab.db fil.sql.

SQL-feil rapporteres, men resten av filen kjores. Avslutningskode 1 betyr at
minst en setning feilet. Eksplisitte BEGIN/COMMIT/ROLLBACK beholdes; en eventuell
uavsluttet transaksjon rulles tilbake naar tilkoblingen lukkes.
"""
import argparse
import sqlite3
import sys
import time
from pathlib import Path


def statements(text):
    """Del bare ved fullstendige SQLite-setninger, ikke ved semikolon i tekst."""
    buffer = ""
    for character in text:
        buffer += character
        if character == ";" and sqlite3.complete_statement(buffer):
            yield buffer.strip()
            buffer = ""
    if buffer.strip():
        # Godta avsluttende kommentarer, men krev semikolon for annen resttekst.
        remaining = "\n".join(
            line for line in buffer.splitlines()
            if line.strip() and not line.lstrip().startswith("--")
        ).strip()
        if remaining:
            raise ValueError("Siste SQL-setning mangler semikolon eller er ufullstendig.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", help="Lokal SQLite-fil, for eksempel lab.db")
    parser.add_argument("sqlfil", help="SQL-fil kodet som UTF-8")
    args = parser.parse_args()
    try:
        commands = list(statements(Path(args.sqlfil).read_text(encoding="utf-8-sig")))
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Kan ikke lese SQL-filen: {error}", file=sys.stderr)
        return 2
    connection = sqlite3.connect(args.database, isolation_level=None)
    connection.execute("PRAGMA foreign_keys = ON")
    failures = 0
    try:
        for number, command in enumerate(commands, 1):
            print(f"\n--- SQL-setning {number} ---")
            print(command)
            start = time.perf_counter()
            try:
                cursor = connection.execute(command)
                if cursor.description:
                    print(" | ".join(column[0] for column in cursor.description))
                    row_count = 0
                    for row in cursor:
                        row_count += 1
                        if row_count <= 20:
                            print(" | ".join("NULL" if value is None else str(value)
                                             for value in row))
                    if row_count > 20:
                        print("... bare de forste 20 resultatlinjene vises")
                    print(f"Resultatlinjer: {row_count}")
                elif cursor.rowcount >= 0:
                    print(f"Berorte rader: {cursor.rowcount}")
                elapsed = (time.perf_counter() - start) * 1000
                print(f"Tid: {elapsed:.3f} ms (lokal kjoretid inkl. henting/utskrift)")
            except sqlite3.Error as error:
                failures += 1
                print(f"SQL-feil: {error}", file=sys.stderr)
        if connection.in_transaction:
            print("MERK: Filen sluttet med en apen transaksjon; den rulles tilbake.",
                  file=sys.stderr)
    finally:
        connection.close()
    print(f"\nFerdig. SQL-feil: {failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
