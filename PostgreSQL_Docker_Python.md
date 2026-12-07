# PostgreSQL og Python i lokal Docker-lab

**Til labøving «Introduksjon til databaser» · 19. november 2026**

Dette er et alternativ til SQLite-sporet. PostgreSQL kjører i en Docker-container på studentens maskin. Python kan kjøres enten lokalt i et virtuelt miljø eller i en ekstra Docker-container. Det er ikke nødvendig å installere PostgreSQL eller `psql` direkte på maskinen.

Oppsettet bruker `postgres:17` og et navngitt Docker-volum. Versjon 17 er valgt bevisst for et stabilt laboppsett, ikke som en påstand om at den er nyeste versjon. `17` følger vedlikeholdsutgivelser innen hovedversjonen. Underviseren kan låse et testet image-digest før semesterstart dersom helt identiske binærfiler er et krav. Ikke endre til hovedversjon 18 eller nyere uten å tilpasse volumsti og planlegge datamigrering: den offisielle containeren endret standardoppsettet for datalagring fra versjon 18. [1]

## Forarbeid før firetimerslabben

Sett av omtrent **30–45 minutter ekstra til første oppsett**, og mer dersom installasjon, nettverk eller virtualisering krever hjelp. Gjør dette før laben. Selve firetimersøkten forutsetter at `SELECT 1` fungerer. Docker-nedlasting og OS-feilsøking skal ikke vurderes som studentens databasekompetanse.

Installer Docker Desktop for Windows eller macOS etter leverandørens veiledning. På Linux kan Docker Engine med Compose-plugin brukes i stedet, eller Docker Desktop. Docker Desktop inkluderer Compose; Windows-oppsettet må kunne kjøre Linux-containere. [2] På maskiner med institusjonelle begrensninger må IT-avdelingen godkjenne installasjonen. Ikke omgå rettighetskrav. SQLite-sporet er reservealternativ hvis Docker ikke er tilgjengelig.

Pakk ut studentpakken i en egen mappe. Kommandoene nedenfor kjøres i mappen der `compose.yaml` ligger. Mappen inneholder blant annet `postgres/`, `python/`, `startfiler_sqlite/` og `grunnlag/`. Ikke del PostgreSQL-datafiler mellom studentene; hver student eller hvert par bruker sitt eget lokale volum.

Kontroller at Docker kjører:

```bash
docker version
docker compose version
```

Hvis Docker ikke finner daemonen, start Docker Desktop eller få hjelp med Docker Engine. Bruk Compose v2-kommandoen `docker compose`, ikke den gamle kommandoen `docker-compose`.

## 1. Sett lokale labvariabler

Kopier `.env.example` til `.env` med filbehandler eller editor. Vis skjulte filer hvis nødvendig. På Windows må filen ikke få navnet `.env.txt`. På macOS/Linux kan dere bruke `cp .env.example .env`; i PowerShell kan dere bruke `Copy-Item .env.example .env`.

Bytt `POSTGRES_PASSWORD` til et eget, enkelt labpassord. Bruk ikke passord fra e-post, universitet eller andre tjenester. For dette enkle filformatet bør dere bruke bokstaver, tall og understrek, uten mellomrom, anførselstegn, `#` eller `$`. De øvrige standardverdiene er:

```text
POSTGRES_DB=databaser
POSTGRES_USER=student
PGHOST=127.0.0.1
PGPORT=55432
```

Passordet skal ikke skrives inn i Python-koden, loggen, KI-prompter eller innleveringen. `.env` er tatt med i `.gitignore`, men dette er ingen garanti mot manuell deling. Compose og Python leser filen; operativsystemets miljøvariabler kan overstyre verdiene. Ikke kjør `docker compose config` og del utskriften ukritisk, fordi den kan vise passordet.

Den offisielle containeren oppretter `POSTGRES_USER` med **superbrukerrettigheter**. [1] Rollen `student` er derfor bare en enkel lokal labrolle, ikke en anbefalt applikasjonsrolle i produksjon. Oppsettet er ikke produksjonsherdet. Bruk bare fiktive data, og ikke åpne porten mot nettverket eller internett.

## 2. Start databasen og sjekk at den er klar

```bash
docker compose up -d --wait --wait-timeout 120 db
docker compose ps
docker compose exec db psql -U student -d databaser -c "SELECT version(), current_database();"
```

`--wait` venter på kjørende/friske tjenester og innebærer bakgrunnskjøring. [3] Compose-filen bruker `pg_isready` i en healthcheck; Python-tjenesten har `depends_on: condition: service_healthy`. Dette skiller en startet prosess fra en database som er klar for tilkobling. [4] Hvis første nedlasting tar lang tid eller kontrollen feiler, se `docker compose logs db` og prøv igjen når oppstarten er ferdig. Ikke slett volumet som første feilsøkingstiltak.

Porten publiseres som `127.0.0.1:55432:5432`, altså bare på maskinens loopback-adresse. Nettverksbildet er:

```text
Python på vertsmaskinen  → 127.0.0.1:55432 → PostgreSQL-containerens port 5432
Python i Docker Compose → db:5432         → PostgreSQL-containerens port 5432
psql i db-containeren   → lokal socket    → samme PostgreSQL-instans
```

Hvis port `55432` er opptatt, velg for eksempel `55434` i `.env` og kjør `docker compose up -d --wait db` på nytt. Python på vertsmaskinen leser den samme portverdien. Python-containeren skal fortsatt bruke `db:5432`, ikke vertsnavnet `localhost`.

Eksemplene på `psql` bruker standardrolle `student` og database `databaser`. Endrer dere disse i `.env`, må flaggene `-U` og `-d` også endres.

## 3. Velg hvor Python skal kjøre

### Alternativ A: Python lokalt på maskinen

Bruk Python 3.10 eller nyere. Opprett et virtuelt miljø og installer Psycopg 3. Binary-varianten gjør at dere ikke trenger å kompilere driveren lokalt.

På macOS/Linux:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r python/requirements.txt
.venv/bin/python python/kontroll.py
```

På Windows i PowerShell:

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r python\requirements.txt
.venv\Scripts\python.exe python\kontroll.py
```

Bruk den fulle stien til miljøets Python også senere. Det er da ikke nødvendig å endre PowerShells policy for aktiveringsskript. Hvis `py` mangler, bruk den Python-kommandoen som finnes på maskinen. Linux kan kreve en egen OS-pakke for `venv`; be labveilederen om hjelp.

### Alternativ B: Også Python i Docker

Dette er et nyttig alternativ hvis lokal Python-installasjon er vanskelig. Kildekoden redigeres fortsatt i mappen på vertsmaskinen, men kjøres i Python-containeren.

```bash
docker compose --profile tools build python
docker compose --profile tools run --rm python python python/kontroll.py
```

Det første `python` etter `--rm` er **tjenestenavnet**, det neste er **programmet** som skal kjøres. For en ferdigstilt oppgave 7:

```bash
docker compose --profile tools run --rm python python python/sporring.py DAT100 H2026
```

En slik engangscontainer fjernes etter bruk. Databasen og databasedataene ligger i den separate `db`-tjenesten og volumet. Bygg Python-bildet på nytt hvis `requirements.txt` endres.

`kontroll.py` skal vise PostgreSQL-versjon, database, rolle, serverkoding og `SELECT 1: OK`. Før oppgave 6 er det normalt at tabellene ikke finnes. Etter lasting av testdata skal kontrollen vise **6 studenter, 4 emner og 8 påmeldinger**.

## 4. Kjør SQL-filene dere selv lager

Oppgave 6 skal fortsatt løses av studenten. Lag `postgres/skjema.sql`; tabellene opprettes derfor **ikke automatisk** når Docker starter. Mappen `postgres/` er montert skrivebeskyttet som `/lab` i databasecontaineren, slik at nye og redigerte SQL-filer er tilgjengelige der.

```bash
docker compose exec db psql -X -v ON_ERROR_STOP=1 -U student -d databaser -f /lab/skjema.sql
docker compose exec db psql -X -v ON_ERROR_STOP=1 -U student -d databaser -f /lab/testdata.sql
docker compose exec db psql -X -v ON_ERROR_STOP=1 -U student -d databaser -f /lab/sporringer.sql
```

Kjør testdata bare én gang på en ny modell. Gjentatt lasting vil gi nøkkelfeil. `ON_ERROR_STOP=1` brukes på vanlige skript for å oppdage den første feilen. [5] Bruk ikke dette flagget når en fil med vilje skal vise en feil og deretter fortsette til `ROLLBACK`; se oppgave 9.

En interaktiv sesjon startes slik:

```bash
docker compose exec db psql -X -U student -d databaser
```

Nyttige `psql`-kommandoer er `\dt` for tabeller, `\d student` for struktur, `\i /lab/sporringer.sql` for fil og `\q` for avslutning. `\timing on` aktiverer klientens tidsmåling. Lagre SQL-filene som UTF-8.

## 5. Slik skiller PostgreSQL-sporet seg fra SQLite-sporet

**Oppgave 1–5:** Samme begreper og datasetter. Python kan brukes til binærtall, koding og JSON. Valg av DBMS endrer ikke Unicode-definisjonen.

**Oppgave 6:** `INTEGER`, `TEXT`, `NOT NULL`, `UNIQUE`, `CHECK` og den sammensatte påmeldingsnøkkelen fungerer i PostgreSQL. Ikke ta med `PRAGMA foreign_keys`; det er SQLite-spesifikt. PostgreSQL håndhever de deklarerte fremmednøklene uten denne bryteren.

**Oppgave 7:** De fem SQL-spørringene er de samme. I PostgreSQL/Python-sporet kjører dere dessuten spørring 2 fra Python ved å ferdigstille `sporring_start.py`. Dette er gjenbruk av en eksisterende spørring, ikke en sjette databaseproblemstilling. Verktøyet bruker `%s` og en separat tuple med verdier. Ikke bygg SQL med f-strenger. [6]

**Oppgave 8:** `CREATE TEMP TABLE` og `ORDER BY` kan brukes i begge systemer. Python-versjonen av innsettingssortering kan kjøres lokalt eller i Python-containeren. En midlertidig tabell lever bare i tilkoblingen som opprettet den.

**Oppgave 9:** PostgreSQL og SQLite har ulike feiltilstander. En feil i en eksplisitt PostgreSQL-transaksjon gjør at vanlige påfølgende kommandoer avvises fram til `ROLLBACK`, eller tilbakeføring til et passende savepoint. Psycopg ruller tilbake når et unntak slipper ut av `conn.transaction()`-blokken. Håndter unntaket **utenfor** blokken. [7] Dette er grunnen til at SQLite-skriptet `sql_lab.py` ikke brukes som PostgreSQL-klient.

**Oppgave 10:** Kjør `postgres/indeksdata.sql`, som bruker `generate_series`. Bruk `EXPLAIN (ANALYZE, BUFFERS)` i stedet for `EXPLAIN QUERY PLAN`. `ANALYZE oppslag` oppdaterer statistikkene. PostgreSQL kan velge sekvensiell skanning, indeks- eller bitmap-skanning ut fra de lokale forholdene; dere skal forklare det dere faktisk observerer, ikke tvinge fram en bestemt plan. [8]

**Bonusoppgave 11:** Bruk `NUMERIC(5,2)` for `x` og `y` hvis dere vil beholde de håndlagde desimalene eksakt og få det tilsiktede like avstandsresultatet. Alternativt bruk `DOUBLE PRECISION`, men diskuter avrundingsforskjeller ved nesten like avstander. En vanlig PostgreSQL-instans er tilstrekkelig; laben krever ikke `pgvector`.

## 6. Stopp, start og sikkerhetskopi

```bash
docker compose stop db
docker compose start db
```

`stop` stopper tjenesten uten å slette data. `docker compose down` fjerner tjenestens containere og nettverk, men ikke det navngitte volumet uten `-v`. Start på nytt med `docker compose up -d --wait db` og kontroller dataene.

Ta et lokalt SQL-uttrekk før større eksperimenter. Kommandoene under unngår shell-avhengig omdirigering og fungerer også når PowerShells filkoding er annerledes:

```bash
docker compose exec db pg_dump -U student -d databaser --file=/tmp/lab_backup.sql
docker compose cp db:/tmp/lab_backup.sql ./backup.sql
```

Uttrekket er en backup, ikke en innleveringsfil eller noe som skal lastes opp til KI. Verifiser en viktig backup ved å gjenopprette den i en **ny** testdatabase, ikke ved å overskrive labdatabasen. `pg_dump` her gjelder databasen, ikke alle globale roller.

**Destruktiv nullstilling:** `docker compose down -v` sletter labens volum og alle databaseendringer i det. Bruk den bare etter at nødvendig SQL/backup er lagret og dere bevisst vil starte denne laben helt på nytt. Kjør fra riktig prosjektmappe. Dette påvirker ikke andre studenters maskiner, men kan påvirke en annen kopi med samme Compose-prosjektnavn på deres egen maskin. For flere kopier brukes forskjellige `-p`-prosjektnavn konsekvent og ulike vertsporter.

Å endre `POSTGRES_PASSWORD` i `.env` bytter ikke automatisk passordet i en allerede initialisert database. Oppstartsvariablene brukes ved første initialisering. [1] Ikke slett eksisterende data for å løse dette; be om hjelp til å endre rollen og oppdatere klientens passord tilsvarende.

## Teknisk teststatus

SQL-oppsettet, testdataene, parameterbindingen og transaksjonsmønsteret er funksjonstestet mot en lokal PostgreSQL 16-instans med Psycopg 3. Containerkonfigurasjonen er utarbeidet mot dokumentasjonen for det offisielle PostgreSQL 17-imaget og kontrollert som YAML. **Docker-containerne er ikke kjørt i denne sandkassen.** Underviseren bør derfor prøve full oppstart på minst én representativ Windows/macOS/Linux-maskin før utdeling. Dette er særlig viktig for rettigheter, bind-mounts, nettverk og første nedlasting.

## Referanser

[1]: https://hub.docker.com/_/postgres "PostgreSQL official Docker image"
[2]: https://docs.docker.com/desktop/ "Docker Desktop overview and installation paths"
[3]: https://docs.docker.com/reference/cli/docker/compose/up/ "Docker Compose up and wait options"
[4]: https://docs.docker.com/compose/how-tos/startup-order/ "Compose startup order and healthchecks"
[5]: https://www.postgresql.org/docs/17/app-psql.html "PostgreSQL 17 psql reference"
[6]: https://www.psycopg.org/psycopg3/docs/basic/params.html "Psycopg passing parameters to SQL queries"
[7]: https://www.psycopg.org/psycopg3/docs/basic/transactions.html "Psycopg transaction management"
[8]: https://www.postgresql.org/docs/17/using-explain.html "PostgreSQL 17 using EXPLAIN"
