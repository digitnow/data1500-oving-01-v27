"""Felles Psycopg-tilkobling. Les kun .env i labmappen; miljo overstyrer filen."""
import os
from pathlib import Path
import psycopg

ROOT = Path(__file__).resolve().parent.parent


def read_env(path=ROOT / '.env'):
    data = {}
    if path.exists():
        for line in path.read_text(encoding='utf-8-sig').splitlines():
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            key, separator, value = line.partition('=')
            if not separator:
                raise ValueError('Ugyldig linje i .env; bruk NAVN=verdi.')
            data[key.strip()] = value.strip().strip('\"\'')
    return data


def connect():
    values = read_env()

    def setting(name, default=None):
        return os.environ.get(name, values.get(name, default))

    password = setting('POSTGRES_PASSWORD')
    if not password:
        raise ValueError('Kopier .env.example til .env og sett et lokalt labpassord.')
    # Autocommit for lesing; grupper endringer med conn.transaction().
    return psycopg.connect(
        host=setting('PGHOST', '127.0.0.1'),
        port=int(setting('PGPORT', '55432')),
        dbname=setting('POSTGRES_DB', 'databaser'),
        user=setting('POSTGRES_USER', 'student'),
        password=password,
        connect_timeout=5,
        application_name='database_lab',
        autocommit=True,
    )
