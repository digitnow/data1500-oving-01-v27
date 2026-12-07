# Labøving: Introduksjon til databaser — PostgreSQL, Docker og Python

**Omfang:** 10 hovedoppgaver, bonusoppgave 11 og tre valgfrie fordypninger A–C.  
**Hoveddel:** 4 lette, 4 middels og 2 avanserte oppgaver; bonusen er den tredje avanserte.  
**Tid:** Cirka 4 timer inkludert 10 minutters oppstart og 10 minutters pause. Docker/Python-installasjon er forarbeid. Ekstraoppgavene kommer i tillegg.  
**Tekniske spor:** PostgreSQL i lokal Docker med Python, eller det opprinnelige SQLite-sporet.  
**Grunnlag:** «Introduksjon til databaser» · **Oppdatert:** 19. november 2026.

Dere bygger et lite system for studentpåmelding med fiktive data. Arbeid individuelt eller i par; ved pararbeid bytter dere på tastaturet og forklarer løsningen hver for dere. Velg ett teknisk spor, ikke gjennomfør begge som dobbeltarbeid.

## Før økten: velg spor og kontroller oppsettet

**PostgreSQL/Python:** Følg [installasjonsveiledningen](PostgreSQL_Docker_Python.md). PostgreSQL ligger i Docker på egen maskin; Python kjører enten lokalt i et virtuelt miljø eller i en valgfri Python-container. Sett av omtrent 30–45 minutter til første oppsett, mer ved behov. Kontroller `SELECT 1` før laben. Tabellene skal dere selv opprette i oppgave 6.

**SQLite:** Bruk filene i `startfiler_sqlite/` og Python-standardbibliotekets `sql_lab.py`, som i den første laben. Dette er reservealternativet hvis maskinen ikke kan kjøre Docker. Aktiver fremmednøkkelkontroll med `PRAGMA foreign_keys = ON;` på hver SQLite-tilkobling; dette gjelder ikke PostgreSQL.

CSV-filen finnes i begge sporenes mapper. SQL-filer for PostgreSQL legges i `postgres/`; denne mappen er synlig som `/lab` i databasecontaineren. Python-maler finnes i `python/`. SQL-filer for SQLite kan kjøres fra `startfiler_sqlite/`. SQL og Python skal lagres som UTF-8. Bruk aldri reelle studentdata eller passord i en innlevering.

## Tidsramme og leveranse

Oppstart 10 minutter; oppgave 1–4: 15 minutter hver; oppgave 5–8: 25 minutter hver; pause etter oppgave 6: 10 minutter; oppgave 9–10: 30 minutter hver. Dette gir 240 minutter. Bonus 11 tar cirka 30 minutter ekstra. Fordypning A–C tar 30–45 minutter hver, og brukes i en senere økt eller som valgfrie alternativer.

PostgreSQL/Python-sporet gjenbruker SQL-en i oppgave 7 fra Python og lar Python erstatte noen SQL-forsøk i oppgave 9. Dette er ikke et ekstra sett med hovedoppgaver. Hvis klassen ikke kjenner Python fra før, bruk de ferdige stillasene og flytt Python-fordypningen til forarbeid eller neste økt.

Lever korte forklaringer, forventede og faktiske resultater samt kjørbar SQL/Python. Oppgi teknisk spor og databaseversjon. Skjermbilder alene er ikke nok. Ikke lever `.env`, passord, virtuelle miljøer eller Docker-volumet. Oppgi eventuell tillatt KI-bruk som beskrevet nedenfor.

## KI-regler for studentene

Hovedlaben løses uten generativ KI med mindre underviseren åpner den særskilte hintvarianten av oppgave 7. Første forsøk, egenprediksjoner, ettertest og muntlig kontroll er alltid KI-frie. Dette omfatter generativ KI i IDE/editor, inline-kodeforslag og agentmodus, ikke bare nettbasert chat. Vanlig syntaksfarging, feilmeldinger, dokumentasjon og ikke-generativ fullføring av skjema-/kolonnenavn er tillatt.

I hintvarianten av oppgave 7 kan KI stille spørsmål og gi begrepshint, men ikke skrive ferdig SQL, testdata eller rapporttekst. I de særskilt merkede fordypningene A–C kan deklarerte KI-utkast til kode og modell tillates, men dere må teste, rette og forklare dem selv. KI-genererte kjøreresultater teller aldri som lokale observasjoner.

Bruk bare godkjent verktøy og fiktive labdata. Ikke last opp passord, private data eller andres besvarelser. Ingen skal måtte kjøpe et KI-abonnement: lærerlagde hintkort er et likeverdig alternativ. Hvis KI viser en full løsning i hintfasen, stopp og avtal en ny variant med veilederen.

---

## Oppgave 1 — Fra bitmønster til verdi

**Nivå:** Lett · **Tid:** 15 minutter  
**Trener:** Binær representasjon, byte og von Neumann-prinsippet.

Et minneområde inneholder bytene `00101010` og `01000001`. Vi vet ikke ennå hvilken datatype programmet bruker.

1. Regn om begge bitmønstrene til desimaltall. Vis posisjonsverdiene dere bruker, for eksempel `32 + 8 + 2`.
2. Skriv desimaltallene `13`, `100` og `255` som bitmønstre med nøyaktig åtte bit. Hvorfor kan ikke `256` representeres som et usignert heltall med åtte bit?
3. Tolk `01000001` som ASCII-tekst. Bruk opplysningen `A = 65`. Forklar hvorfor den samme byten også kan tolkes som et tall.
4. Tegn en enkel skisse med prosessor, arbeidsminne og varig lagring. Marker hvor programinstruksjoner og data ligger i den klassiske von Neumann-modellen, og hvor databasefilen ligger når programmet ikke kjører.

**Lever:** Utregningene og en skisse med en forklaring på 3–5 setninger. Skill mellom logiske 0/1-verdier og de fysiske tilstandene som representerer dem.

**Hint:** Bitposisjonene i en byte har vektene `128, 64, 32, 16, 8, 4, 2, 1`.

## Oppgave 2 — ASCII, Unicode og UTF-8 i praksis

**Nivå:** Lett · **Tid:** 15 minutter  
**Trener:** Forskjellen mellom kodepunkt og bytekoding.

Undersøk strengene `A`, `å` og `Sølvi Øst`. Tegnene er skrevet i sin vanlige, forhåndssammensatte form; ikke erstatt `å` med en kombinasjon av flere kodepunkter.

1. Finn antall Unicode-kodepunkter og antall UTF-8-byte i hver streng. Med Python kan dere bruke koden under. Har dere ikke Python, tell kodepunktene og bruk regelen at ASCII-tegnene her krever én byte og `ø`, `Ø` og `å` krever to.
2. Vis UTF-8-bytene for `A` og `å` heksadesimalt. Kodepunktet for `å` er `U+00E5`. Er `U+00E5` og UTF-8-bytene det samme? Forklar.
3. Prøv å kode `Sølvi Øst` som ASCII med `"Sølvi Øst".encode("ascii")`. Uten Python: forklar hvilken feil dere forventer, og hvorfor.
4. Et navn skal overføres mellom to systemer. Foreslå én konkret avtale som hindrer tegnfeil, og to testnavn som avdekker at en løsning bare støtter ASCII.

```python
for tekst in ["A", "å", "Sølvi Øst"]:
    data = tekst.encode("utf-8")
    print(repr(tekst), len(tekst), len(data), data.hex(" "))
```

**Lever:** Tall og heksadesimale byte, eventuelt feilmeldingen, og 3–5 setninger om koding. I denne oppgaven bruker vi `len(tekst)` til å telle kodepunkter, ikke alle mulige menneskelig oppfattede tegn.

## Oppgave 3 — De samme dataene som CSV og JSON

**Nivå:** Lett · **Tid:** 15 minutter  
**Trener:** Filformater, struktur og tolkning.

Åpne `pameldinger_flat.csv` som UTF-8-tekst. Filen bruker semikolon som feltseparator. Én rad er én påmelding, så samme student kan stå på flere rader.

1. Identifiser feltene og forklar hvorfor studentnavn og emnenavn blir gjentatt. Bruk CSV-filen i mappen for det valgte sporet.
2. Skriv én rad som et gyldig JSON-objekt. Behold studentnummeret som et tall, og feltene `navn`, `epost`, `emnekode`, `emnenavn`, `faglaerer` og `semester` som tekst.
3. Lag deretter ett JSON-objekt for student `1001` med en liste over studentens påmeldinger. Ikke mist informasjonen om semester.
4. Forklar hvordan et semikolon inne i et felt må håndteres i CSV, og hvorfor komma eller anførselstegn i JSON ikke bare kan behandles som vilkårlige skilletegn.

**Lever:** To JSON-objekter og en kort forklaring. Valider gjerne JSON med `python3 -m json.tool fil.json`.

**Hint:** Nesting er mulig i JSON, men gjør ikke en tekstfil til et system med transaksjoner og fremmednøkkelkontroll.

## Oppgave 4 — Fra magnetbånd til moderne datalagre

**Nivå:** Lett · **Tid:** 15 minutter  
**Trener:** Historisk forståelse og valg mellom fil og DBMS.

Bruk forelesningsnotatene; oppgaven krever ikke ny nettsøk.

1. Ordne disse seks kortene kronologisk: magnetbåndbasert filbehandling på 1950-tallet; RAMAC i 1956; hierarkisk IMS i 1968; Codds relasjonsmodell i 1970; NoSQL-bølgen sent på 2000-tallet; vektorsøk i moderne databaser fram til 2026.
2. Beskriv hva direkte disktilgang forbedret sammenlignet med sekvensiell lesing på bånd. Beskriv også hva relasjonsmodellen forbedret sammenlignet med hardkodet navigasjon i trær og nettverk.
3. Velg mellom en enkel fil og et DBMS i to situasjoner: et lite engangsuttrekk for én bruker, og emnepåmelding som oppdateres samtidig av mange brukere. Begrunn med minst to konkrete behov i hver situasjon.

**Lever:** En kort tidslinje og omtrent 150 ord med forklaring. Unngå påstanden om at nye teknologier automatisk erstatter alle eldre løsninger.

---

## Oppgave 5 — Modellér studentpåmelding

**Nivå:** Middels · **Tid:** 25 minutter  
**Trener:** Entiteter, mange-til-mange-relasjon og nøkler.

Studieadministrasjonen bruker `pameldinger_flat.csv`. Systemet skal kunne registrere studenter uten påmeldinger og emner uten studenter. To studenter kan ha samme navn. Samme student kan ta samme emne i forskjellige semestre, men ikke ha to identiske påmeldinger i samme semester.

1. Beskriv ett oppdateringsproblem, ett innsettingsproblem og ett sletteproblem som følger av flatfilen. Bruk konkrete eksempler.
2. Lag tre tabeller: `student`, `emne` og `pamelding`. Angi felter, primærnøkler og fremmednøkler. Ta med `kapasitet` i `emne` og `semester` i `pamelding`.
3. Tegn sammenhengene og marker kardinalitet. Forklar hvorfor `pamelding` er nødvendig mellom `student` og `emne`.
4. Begrunn hvorfor `student_id` er bedre som primærnøkkel enn `navn`. Velg en sammensatt nøkkel som hindrer doble påmeldinger uten å hindre ny påmelding i et annet semester.

For denne introduksjonslabben antar vi at emnenavn, faglærer og kapasitet er de samme i alle semestre. I et reelt system kan et eget emnetilbud per semester være nødvendig; dere trenger ikke modellere dette nå.

**Lever:** Modellskisse og 5–8 setninger med begrunnelser. Det kreves ikke formell dokumentasjon av alle normalformer.

## Oppgave 6 — Opprett tabeller og test integritet

**Nivå:** Middels · **Tid:** 25 minutter  
**Trener:** `CREATE TABLE`, datatyper og integritetsregler.

Skriv `skjema.sql` ut fra modellen deres. Bruk disse navnene og feltene slik at de felles testdataene kan lastes:

```text
student:   student_id, navn, epost
emne:      emnekode, emnenavn, faglaerer, kapasitet
pamelding: student_id, emnekode, semester
```

1. Bruk `INTEGER` for studentnummer og kapasitet, og `TEXT` for de øvrige feltene. Gjør alle feltene obligatoriske med `NOT NULL`. Definer nødvendige primær- og fremmednøkler, og krev unik e-post.
2. Legg på regelen `CHECK (kapasitet >= 0)`. Påmeldingens nøkkel skal inkludere semester.
3. Kjør først `skjema.sql`, deretter sporets `testdata.sql`, i den lokale labdatabasen. PostgreSQL-filer kjøres med `psql` i containeren, ikke med SQLite-verktøyet. Sjekk at dere har 6 studenter, 4 emner og 8 påmeldinger. Bruk `SELECT COUNT(*) FROM ...;`.
4. Lag `integritetstester.sql`. Test en identisk påmelding, en påmelding for student `9999`, en negativ kapasitet og en ny student med en allerede brukt e-post. Bruk forskjellige SQL-setninger; alle fire skal avvises. Kontroller etterpå at radantallene er uendret.

**Lever:** Skjemaet og testene med resultat eller feilmelding. For hver feil skal dere navngi regelen som hindret den.

**Hint:** En sammensatt nøkkel skrives som `PRIMARY KEY (felt1, felt2, felt3)`. En fremmednøkkel kan skrives som `FOREIGN KEY (student_id) REFERENCES student(student_id)`.

**Viktig:** `CHECK (kapasitet >= 0)` hindrer negativ kapasitet, men teller ikke antall påmeldinger. Den hindrer derfor ikke alene at et emne blir overbooket.

### Pause — 10 minutter

## Oppgave 7 — Still spørsmål med SQL

**Nivå:** Middels · **Tid:** 25 minutter  
**Trener:** Filtrering, sammenkobling, gruppering og manglende relasjoner.

Skriv og kjør følgende fem spørringer i `sporringer.sql`. Bruk `ORDER BY` der det er angitt. Ikke endre det felles datasettet. I PostgreSQL-sporet kjøres filen med `psql`; Python-delen under gjenbruker én av spørringene.

1. Vis studentnummer og navn for alle studenter, sortert etter studentnummer.
2. Vis studentnummer og navn for studentene på DAT100 i H2026. Sorter etter studentnummer.
3. Vis emnekode, emnenavn og semester for påmeldingene til student `1001`, sortert etter semester og emnekode.
4. Vis alle emner og antall påmeldinger i H2026, også emner med null påmeldinger. Sorter etter emnekode.
5. Vis studentene som ikke har noen påmelding i H2026. En student som bare er påmeldt i V2026 skal være med. Sorter etter studentnummer.

**PostgreSQL/Python:** Kopier `python/sporring_start.py` til `python/sporring.py`. Implementer `hent_studenter(conn, emnekode, semester)` ved å gjenbruke spørring 2 og bruke to `%s`-plassholdere med separat parametertuppel. Kjør den med `DAT100 H2026`, `DAT100 V2026` og `HIS100 H2026`. Dere skal få henholdsvis tre, én og ingen studenter. Bruk ikke f-strenger eller strengkonkatenering til å sette brukerverdier inn i SQL.

**Lever:** SQL og resultater, og Python-filen hvis dere følger PostgreSQL/Python-sporet. Forklar med én setning hvorfor en vanlig `INNER JOIN` ikke er tilstrekkelig når emner uten påmeldinger skal vises.

**Hint:** Se på `JOIN`, `LEFT JOIN`, `GROUP BY`, `COUNT(p.student_id)` og `NOT EXISTS`. Når dere bruker `LEFT JOIN`, kan et semesterfilter i `WHERE` fjerne radene dere ville bevare. Prøv å legge dette filteret i `ON`.

## Oppgave 8 — Innsettingssortering og `ORDER BY`

**Nivå:** Middels · **Tid:** 25 minutter  
**Trener:** Algoritmisk sortering og forskjellen mellom resultatorden og fysisk lagring.

Bruk listen `[42, 17, 8, 32, 17]`. Sorter stigende med innsettingssortering, uten å bruke en innebygd sorteringsfunksjon til selve løsningen.

1. Vis listen etter hver ytre iterasjon. Marker delen som allerede er sortert.
2. Implementer algoritmen i Python, eller skriv detaljert pseudokode og spor den manuelt. Tell antall flyttinger av en eksisterende verdi ett hakk mot høyre. Ikke tell plasseringen av nøkkelverdien som en slik flytting.
3. Kontroller sluttresultatet. Forklar kort hvorfor algoritmen kan kreve kvadratisk arbeid når listen er i motsatt rekkefølge.
4. Kjør SQL-utdraget nedenfor og sammenlign resultatet med algoritmen. Forklar hvorfor `ORDER BY` ikke betyr at radene nødvendigvis er fysisk lagret i denne rekkefølgen, og hvorfor dere ikke bør stole på resultatorden uten `ORDER BY`.

```sql
CREATE TEMP TABLE tall (verdi INTEGER NOT NULL);
INSERT INTO tall VALUES (42), (17), (8), (32), (17);
SELECT verdi FROM tall ORDER BY verdi;
```

**Lever:** Iterasjonsspor, kode eller pseudokode, antall flyttinger og 3–5 setninger om sammenhengen med databasesortering. Kjør utdraget i en ny tilkobling hvis dere må gjenta det; tabellen er midlertidig.

---

## Oppgave 9 — En påmeldingsoverføring som transaksjon

**Nivå:** Avansert · **Tid:** 30 minutter  
**Trener:** Atomisitet, tilbakeføring og feil underveis.

Student `1001` er påmeldt DAT100 i H2026 og skal flyttes til NET100 i samme semester. Overføringen krever to endringer. Bruk én SQL-fil per forsøk, slik at `BEGIN`, alle mellomliggende setninger og `ROLLBACK` eller `COMMIT` kjøres på samme tilkobling.

**PostgreSQL/Python:** Gjør punkt 1 i SQL. Dere kan deretter gjøre punkt 2 og feildelen i punkt 3 gjennom `python/transaksjon.py`, laget fra `transaksjon_start.py`, i stedet for flere SQL-filer. Bruk `with conn.transaction():`, parameterisert DELETE/INSERT og kontroller at DELETE berører akkurat én rad. Håndter feil utenfor transaksjonsblokken. `--test-rollback` skal gi et kontrollert avbrudd etter begge endringene. Kontrollér også resultatet fra en ny tilkobling.

1. Skriv `overforing_rollback.sql`: Start med `BEGIN;`, slett studentens DAT100-påmelding, sett inn NET100-påmeldingen og vis studentens påmeldinger før dere avslutter med `ROLLBACK;`. Åpne deretter en ny tilkobling og kontroller at DAT100-påmeldingen fremdeles finnes og NET100-påmeldingen ikke finnes.
2. Lag en tilsvarende fil som avslutter med `COMMIT;`. Kontroller resultatet fra en ny tilkobling. Flytt så studenten tilbake med en ny, fullført transaksjon, slik at utgangspunktet gjenopprettes.
3. Fremprovoser en feil: Start en transaksjon, slett DAT100-påmeldingen, og prøv deretter å sette inn studentens PRO100-påmelding i H2026 på nytt. Denne finnes allerede. Kjør eksplisitt `ROLLBACK;` etter feilen og kontroller at DAT100-påmeldingen er tilbake. I SQLite kan `sql_lab.py` fortsette etter feilen. I PostgreSQL kan dere kjøre feileksperimentet interaktivt eller med `psql -v ON_ERROR_STOP=0 -v ON_ERROR_ROLLBACK=off`, slik at filen også når `ROLLBACK`. I en feilrammet PostgreSQL-transaksjon avvises vanlige kommandoer fram til tilbakeføring; `ON_ERROR_ROLLBACK` skal ikke aktivere skjulte savepoints i dette eksperimentet. For Python lar dere feilen slippe ut av `conn.transaction()` før den håndteres.
4. Forklar hvorfor det er risikabelt å lagre de to endringene som separate, fullførte operasjoner. Knytt forklaringen til atomisitet og varighet. Forklar også hvorfor en feil i én setning ikke alltid automatisk ruller tilbake hele transaksjonen.

**Lever:** SQL for forsøkene, dokumentert tilstand før og etter, og 5–8 setninger med forklaring. Databasen skal til slutt ha de opprinnelige åtte påmeldingene.

**Avgrensning:** Dere tester ikke to samtidige klienter. En transaksjon er heller ikke i seg selv en kapasitetssjekk. Reglene for siste ledige plass og riktig isolasjon må utformes særskilt.

## Oppgave 10 — Hva endrer en indeks?

**Nivå:** Avansert · **Tid:** 30 minutter  
**Trener:** Spørringsplan, selektivitet og kostnaden ved indekser.

De åtte påmeldingene er for få til en nyttig ytelsesobservasjon. Lag derfor en separat, syntetisk tabell ved å kjøre sporets `indeksdata.sql`. Den lager 100 000 oppslagsrader. Dette er forsøksdata uten fremmednøkler til de seks studentene, ikke en erstatning for produksjonsmodellen. Tabellen har i utgangspunktet bare primærnøkkelindeksen.

1. Kjør denne spørringen og noter antall resultatlinjer. I SQLite viser `sql_lab.py` bare de første 20, men teller alle. I PostgreSQL kan dere kontrollere antall separat med `COUNT(*)` og se hele resultatet i `psql`. Ikke mål en annen spørring bare fordi den gir en kortere utskrift.

```sql
SELECT student_id
FROM oppslag
WHERE emnekode = 'DAT100' AND semester = 'H2026'
ORDER BY student_id;
```

2. SQLite: bruk `EXPLAIN QUERY PLAN`. PostgreSQL: bruk `EXPLAIN (ANALYZE, BUFFERS)` foran den samme spørringen, etter at `ANALYZE oppslag;` er kjørt. Lagre eller kopier planen og identifiser hvordan tabellen leses og hvordan resultatet sorteres. I PostgreSQL kjører `EXPLAIN ANALYZE` spørringen; bruk bare den lesende SELECT-en her.
3. Lag en indeks på `(emnekode, semester, student_id)` med `CREATE INDEX`. Kjør spørringen og planen igjen. Kontroller at resultatet ikke er endret. Forklar hva som er endret i planen, og hvorfor denne rekkefølgen på indeksfeltene kan passe spørringen.
4. Ta tre tidsmålinger før indeksen opprettes og tre etter opprettelsen. SQLite: bruk samme SELECT og hjelpeskriptets måling. PostgreSQL: noter `Execution Time` fra tre kjøringer av `EXPLAIN (ANALYZE, BUFFERS)` i hver tilstand. Velg samme metode før og etter; ikke bland serverens tid med Python-/nettverks-/utskriftstid. Diskuter hvorfor cache og små tidsforskjeller alene ikke beviser at en indeks er god. Bruk planen som viktigere belegg enn én måling. Ingen bestemt PostgreSQL-plannode skal tvinges fram.
5. Beskriv én kostnad ved indeksen for `INSERT` og én kostnad for lagringsplass. Ville denne indeksen nødvendigvis hjelpe et søk som bare filtrerer på studentnummer? Begrunn uten å kreve en ny måleserie.

**Lever:** Indeksdefinisjon, plan før og etter, seks tidsmålinger, resultattelling og en forklaring på 5–8 setninger. Ingen bestemt hastighetsgevinst kreves for godkjent besvarelse.

**Hint:** SQLite-planen utfører ikke resultatspørringen. PostgreSQL `EXPLAIN ANALYZE` utfører den, men erstatter vanlig resultatutskrift med en plan. Kontroller derfor resultatet separat. Estimerte PostgreSQL-kostnader er ikke millisekunder. SQL uten `ORDER BY` lover ikke sortert resultat selv om en indeks brukes.

---

## Bonusoppgave 11 — En liten modell av vektorsøk

**Nivå:** Avansert · **Tid:** Cirka 30 minutter ekstra  
**Trener:** Likhetssøk og samspillet mellom strukturerte data og vektorer.

En læringsportal vil finne notater som ligner et spørsmål. Dere trenger ikke en AI-modell, et API eller en vektorutvidelse. Bruk disse håndlagde, todimensjonale vektorene som en forenklet modell:

```text
1  «SQL og JOIN»              [0.9, 0.1]
2  «Primær- og fremmednøkler»  [0.8, 0.2]
3  «UTF-8 og tekstkoding»     [0.2, 0.9]
4  «Magnetbånd og disklager»  [0.1, 0.8]

Spørringsvektor:              [0.85, 0.15]
```

1. Lag tabellen `notat(notat_id, tittel, x, y)` med en primærnøkkel og passende datatyper. SQLite: INTEGER/TEXT/REAL. PostgreSQL: INTEGER/TEXT og gjerne `NUMERIC(5,2)` for de håndlagde desimaltallene. Sett inn de fire radene.
2. Beregn kvadrert euklidisk avstand til spørringsvektoren med SQL, og returner de to nærmeste notatene. Med binære flyttall kan matematisk like avstander få små forskjeller; diskuter det hvis rekkefølgen mellom notat 1 og 2 varierer. Formelen er `(x - qx) * (x - qx) + (y - qy) * (y - qy)`. Kvadrert avstand gir samme rangering som euklidisk avstand, så dere trenger ingen kvadratrotfunksjon. Bruk `ORDER BY avstand, notat_id LIMIT 2` for et deterministisk resultat ved lik avstand.
3. Forklar forskjellen mellom å finne eksakt emnekode og å finne nærliggende vektorer. Beskriv hvorfor likhet ikke garanterer at et notat er korrekt eller at brukeren har lov til å lese det.
4. Skisser hvor originaltekst, kildehenvisning og tilgangsregler bør lagres i et ekte system.

**Lever:** Skjema, data, spørring, resultater og omtrent 100 ord med refleksjon. Vektorene er konstruert for øvingen og er ikke ekte, modellgenererte embeddings. Dere trenger ikke bygge omtrentlig vektorindeks.

## Kjennetegn på en god besvarelse

En god besvarelse viser både hva dere gjorde og hvorfor det virker. Tallkonverteringer og koding må være etterprøvbare. Datamodellen må bevare informasjon og gi entydige nøkler. SQL-en må kunne kjøres på nytt på en ny database. Feiltestene skal faktisk bli avvist, transaksjonene skal få riktig sluttresultat, og indeksforklaringen skal bygge på observert plan. Alternative modeller og formuleringer kan være riktige når dere forklarer forutsetningene.

## Faglig grunnlag

Oppgavene bygger på «Introduksjon til databaser», særlig delene om von Neumann-prinsippet, binære data, ASCII/Unicode/UTF-8, CSV/JSON, innsettingssortering, databasehistorie, påmeldingsmodellen og DBMS-funksjoner. Bruk forelesningsnotatene som første oppslagsverk. SQLite er det enkle filbaserte alternativet; PostgreSQL i lokal Docker er klient–server-alternativet. Teknisk dokumentasjon og forskjeller mellom systemene finnes i [PostgreSQL/Docker/Python-veiledningen](PostgreSQL_Docker_Python.md).


---

## Valgfri KI-hintvariant av oppgave 7 — 25 minutter

Underviseren kan bruke denne som **erstatning for den vanlige oppgave 7-blokken**, ikke som 25 ekstra minutter. De øvrige spørringene og Python-gjenbruket flyttes da til etterarbeid. Fokus er kravet «alle emner, også dem med null påmeldinger i valgt semester».

Dere får følgende bevisst feilaktige forslag fra læreren. Det er et øvingsforslag, ikke et autentisk KI-svar:

```sql
SELECT e.emnekode, e.emnenavn, COUNT(p.student_id) AS antall
FROM emne AS e
LEFT JOIN pamelding AS p ON p.emnekode = e.emnekode
WHERE p.semester = 'H2026'
GROUP BY e.emnekode, e.emnenavn
ORDER BY e.emnekode;
```

**Første 5 minutter, uten KI:** Forutsi resultatet for et tomt emne, et emne med bare V2026-påmeldinger og et emne med flere H2026-påmeldinger. Forklar eller skisser eget forslag før kjøring.

**Neste 5 minutter, hintfase:** Be godkjent KI om ett spørsmål om gangen, uten ferdig SQL eller testdata. Eksempel: «Ikke skriv SQL eller fasit. Still ett spørsmål om hva som skjer med høyresidens verdier når et emne ikke har match. Vent på svaret mitt.» Lærerens hintkort kan brukes i stedet.

**Neste 10 minutter, lokal undersøkelse:** Lag selv et minimalt moteksempel i separate midlertidige testtabeller eller en testkopi. Bevar hoveddatasettet uendret. Kjør lærerforslaget og egen retting, og sammenlign med prediksjonen. Undersøk også hva `COUNT(*)` teller sammenlignet med `COUNT(p.student_id)`. Faktisk kjøring er nødvendig; et KI-svar er ikke et resultat.

**Siste 5 minutter, uten KI:** Læreren gir nye data og nytt målsemester. Forutsi tellingene og forklar eller tilpass SQL-en uten tidligere KI-svar. Dere vurderes på radbevaring, semesteravgrensning og hva som telles.

Lever en kort KI-logg: verktøy/dato, faktiske prompter eller hintkort, hva dere delte, hvilken påstand dere kontrollerte i fagkilde og lokal kjøring, og én konkret endring i egen forståelse. Ikke lever privat samtalehistorikk eller passord. Loggen og ettertesten brukes til læring, ikke som sikre bevis på hvem som skrev koden.

## Fordypning A — Et moteksempel som avslører feil SQL

**Nivå:** Avansert · **Tid:** 30–45 minutter ekstra · **KI:** Deklarerte kode- og testdatautkast kan tillates.

Læreren gir to spørringer som hevder å vise alle emner med antall påmeldinger i et valgt semester. Minst ett forslag har en feil i plasseringen av semesterfilteret eller i telleuttrykket.

1. Før KI-bruk: skriv hva dere tror er galt og hvilket datasett som kan avsløre det.
2. Lag et så lite fiktivt datasett som mulig som får forslagene til å gi forskjellige resultater. KI kan foreslå utkast, men dere må kjøre dem lokalt og begrunne hver nødvendig rad.
3. Fjern én rad eller endre semesteret i én påmelding. Undersøk om moteksemplet fortsatt virker. Forklar hvorfor et moteksempel kan avkrefte generell korrekthet, mens noen vellykkede tester ikke beviser den.

**Lever:** Begge SQL-forslag, testdata, prediksjoner og faktiske resultater, samt forklaring av hva dere beholdt eller forkastet fra KI. En kort individuell muntlig variant med nytt semester gjennomføres uten KI.

## Fordypning B — Når er sekvensiell skanning riktig?

**Nivå:** Avansert · **Tid:** 30–45 minutter ekstra · **KI:** Deklarerte SQL-/Python-utkast kan tillates.

Bygg videre på PostgreSQL-datasettet i oppgave 10. Sammenlign filter på `DAT100` med filter på `PRO100`, med samme semester og indeks. Oppgaven utvider den første indeksøvelsen med **selektivitet**, altså hvor stor del av dataene som passer filteret.

1. Før KI-bruk: forutsi hvorfor få og mange treff kan gi forskjellige gode planer.
2. Kontroller treffantallet lokalt. Ta tre faktiske `EXPLAIN (ANALYZE, BUFFERS)`-målinger per filter og noter versjon, datamengde, indeks og rekkefølge.
3. Forklar observerte plannoder og forskjellen mellom estimerte og faktiske radantall. Hvis samme plan brukes for begge filtrene, forklar dette uten å endre innstillinger for å tvinge et ønsket svar.
4. Vurder en KI-påstand som «indeks er alltid raskest». Begrens konklusjonen til det dere faktisk har undersøkt.

**Lever:** Kjørbar SQL, originale lokale planutskrifter, måleserie og begrunnelse. KI-genererte typiske planer godtas ikke som målinger. Forsvar én uvarslet, likeverdig filterendring muntlig uten KI.

## Fordypning C — Samme emne, forskjellige semestre

**Nivå:** Avansert · **Tid:** 30–45 minutter ekstra · **KI:** Deklarerte modell- og kodeutkast kan tillates.

Opphev forenklingen i oppgave 5: DAT100 skal kunne ha ulike faglærere og kapasiteter i H2026 og V2027. En student kan være påmeldt ett tilbud i hvert semester, men ikke to ganger til samme tilbud.

1. Før KI-bruk: skisser hvordan nøklene og sammenhengene må endres.
2. Lag en egen `emnetilbud`-relasjon eller en annen begrunnet modell. Implementer den i en separat testkopi uten å miste gamle påmeldinger.
3. Vis to tilbud av samme emne med forskjellige kapasiteter. Test lovlig påmelding til begge, avvist dobbeltpåmelding og avvist påmelding til et tilbud som ikke finnes.
4. Forklar hvor KI-utkastet var nyttig, utilstrekkelig eller feil. Presiser at et kapasitetstall og en fremmednøkkel ikke alene hindrer overbooking.

**Lever:** Modell før/etter, migrering eller eksplisitt testoppsett, lokale testresultater og begrunnelse. Vis uten KI hvilke rader og nøkler som berøres når læreren legger til et nytt semester eller endrer bare én kapasitet.

«KI-robust» betyr at etterprøving og selvstendig forklaring er sentralt. Ingen av oppgavene er KI-sikre, og lokale logger eller skjermbilder beviser ikke forfatterskap. Følg underviserens publiserte hjelpemiddelregler og samme vurderingskriterier for alle.
