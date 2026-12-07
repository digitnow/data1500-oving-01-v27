# Forelesningsnotater: Introduksjon til databaser

**Varighet:** 3 timer (180 minutter, inkludert 10 minutters pause)  
**Nivå:** Første introduksjon til databaser  
**Oppdatert:** 30. oktober 2026  
**Forfatter:** Manus AI

## Læringsmål

Etter forelesningen skal studentene kunne forklare forskjellen mellom en fil og et databasehåndteringssystem (DBMS), og skissere hvorfor en database trenger datamodell, integritetsregler og spørringer. De skal kunne følge veien fra fysiske biter til tegn, felter, rader og tabeller. De skal også kunne beskrive hovedtrekk i utviklingen fra hullkort og magnetbånd til relasjonsdatabaser, distribuerte systemer og vektorsøk.

Studentene skal dessuten kunne gjenkjenne når UTF-8 er nødvendig, og hvorfor «ett tegn» ikke alltid betyr «én byte». Til slutt skal de kunne lage en enkel relasjonell modell med primærnøkler og fremmednøkler, og forklare hvorfor indeksering og sortering kan gjøre oppslag raskere.

![Fra fysiske signaler til databasespørringer](fra_bit_til_sporring.png)

## Kjørplan for tre timer

- **00:00–00:10 — Start og forventninger.** Hva mener vi med data, fil og database? Presenter læringsmålene og det gjennomgående eksempelet: studentpåmelding til emner.
- **00:10–00:30 — Fra fysisk lagring til biter.** Von Neumann-stil, binære mønstre, byte, tall, tekst og lagringsmedier.
- **00:30–01:00 — Studentaktivitet 1: anonym bakgrunnskartlegging.** Individuelt spørreskjema, samtale med sidemann og felles oppsummering.
- **01:00–01:20 — Tegn, filer og formater.** ASCII, Unicode, UTF-8, CSV, JSON og en enkel kontrast mellom fil og DBMS.
- **01:20–01:30 — Sortering som lagringsproblem.** Demonstrer innsettingssortering med tallkort og knytt det til `ORDER BY` og indekser.
- **01:30–01:40 — Pause.**
- **01:40–02:05 — Historisk utvikling.** Fra sekvensiell lagring på 1950-tallet til relasjonelle, distribuerte og AI-nære databaser i 2026.
- **02:05–02:35 — Studentaktivitet 2: fra regneark/fil til datamodell.** Pararbeid med et påmeldingsscenario, etterfulgt av kort plenumsdeling.
- **02:35–02:52 — Hva et DBMS gjør.** Skjema, SQL, transaksjoner, indekser, samtidighet, tilgangsstyring, sikkerhetskopi og gjenoppretting.
- **02:52–03:00 — Oppsummering og exit-ticket.** Tre korte kontrollspørsmål og en bro til neste forelesning.

---

## 00:00–00:10 — Åpning: fra «data» til database

Start med spørsmålet: **Hvor lagres dataene når du bestiller en flybillett, betaler med kort eller melder deg på et emne?** La studentene foreslå «i en app», «på en server» eller «i skyen». Presiser deretter at dette er nyttige, men ufullstendige svar. En app er vanligvis en klient. «Skyen» er datamaskiner, lagring og nettverk som noen andre drifter. I kjernen finnes ofte en eller flere databaser.

Bruk denne arbeidsdefinisjonen: **Data er registrerte verdier som kan tolkes i en sammenheng.** Tallet `42` betyr lite alene, men kan bety studentnummer, antall studiepoeng, temperatur eller pris i kroner. En database gir data struktur og regler, slik at dataene kan brukes, deles og endres på en kontrollert måte.

Forklar forskjellen tidlig:

- En **fil** er en avgrenset samling byte, for eksempel `studenter.csv`, et bilde eller en PDF. Operativsystemet hjelper oss med navn, mapper og rettigheter, men filformatet og reglene må applikasjonen selv forstå og håndheve.
- En **database** er en organisert samling data med en modell. Et **DBMS** er programvaren som lagrer, finner, oppdaterer, beskytter og gjenoppretter dataene. Et DBMS kan håndheve at en student finnes før studenten meldes på et emne, at e-post er unik, og at en pengeoverføring ikke blir halvveis gjennomført.

Presenter det gjennomgående scenariet: «Universitetet vil vite hvem som er meldt på hvilket emne. En student kan være påmeldt flere emner, og hvert emne kan ha mange studenter.» Studentene skal komme tilbake til dette i aktivitet 2.

---

## 00:10–00:30 — Fra fysisk lagring til data vi kan spørre etter

### Von Neumann-stil: samme minne, samme biter

I den klassiske lagret-program-modellen ligger både instruksjoner og data i minnet. Prosessoren henter instruksjoner fra minnet og leser eller skriver data der. Dette er grunnideen i von Neumann-arkitektur, selv om faktiske maskiner i dag har mange optimaliseringer, hurtigminner og særtrekk. [1]

Poenget for databaser er enkelt: Maskinen ser ikke «student», «navn» eller «tabell» direkte. Den ser bitmønstre. Betydningen kommer fra programmet og datamodellen som tolker mønstrene.

På fysisk nivå brukes to pålitelige, atskilte tilstander. I ulike teknologier kan det være høyt/lavt spenningsnivå, ladet/uladet celle eller magnetisering i to retninger. Vi gir tilstandene navnene `0` og `1`. En bit har én av to verdier. Åtte bit er én byte; det er standarddefinisjonen av en byte. [2]

```text
bit:        1
4 bit:      1101                 = 13 i titallssystemet
1 byte:     01000001             = 65 i titallssystemet = bokstaven A i ASCII/UTF-8
4 byte:     00000000 00000000 00000000 00101010 = 42 som et 32-bits heltall
```

Stopp opp ved to presiseringer. For det første er `13` og `1101` to skrivemåter for samme matematiske verdi, akkurat som `tretten` er en tredje skrivemåte. For det andre sier bitene alene ikke hvilken datatype de har. Det samme mønsteret kan være en heltallsverdi, en del av et flyttall, noen tegn eller en maskininstruksjon. Tolkningsreglene avgjør.

**Eksempel: penger.** Desimaltallet `0,1` kan ikke alltid representeres eksakt i binær flyttallsform. Derfor lagrer økonomisystemer ofte beløp som et heltall i minste enhet, for eksempel `1099` øre, eller bruker en presis desimaltype. Dette er ikke bare en programmeringsdetalj; det er en datamodelleringsbeslutning.

### Fra lagringsmedium til logisk struktur

Ved varig lagring ligger bitene ikke bare i arbeidsminnet. De ligger på et fysisk medium, for eksempel en SSD eller harddisk. Et DBMS deler normalt lagringen inn i blokker eller sider og organiserer rader, indekser og endringslogger i slike enheter. Dette er den **fysiske modellen**.

Bruk denne kjeden på tavlen:

```text
fysisk tilstand → bit → byte → tegn/tall → felt → rad/dokument → tabell/samling → database → spørringsresultat
```

En viktig idé i databaser er at den logiske modellen skal være mer stabil enn den fysiske. En bruker skal kunne spørre «hvilke studenter er påmeldt DAT100?» uten å vite hvilken SSD-side en rad ligger på. Codd formulerte nettopp dette kravet om å skjerme brukeren mot intern representasjon som et hovedpoeng i relasjonsmodellen. [7]

---

## 00:30–01:00 — Studentaktivitet 1: Kartlegg forkunnskaper og spørsmål

### Formål og ramme

Si tydelig: «Dette er ikke en prøve. Målet er å tilpasse eksemplene og finne hva vi må forklare ekstra godt.» Ikke be om navn, studentnummer eller andre personopplysninger. Velg papir, anonymt digitalt skjema eller en kombinasjon.

### Gjennomføring: 30 minutter

**0–2 minutter: sett rammen.** Forklar anonymitet og vis spørsmålene på skjerm eller del dem ut.

**2–10 minutter: individuelt skjema.** Studentene svarer kort på spørsmålene under. Alternativene «kan ikke ennå» og «usikker» må være synlige og like legitime som «kan godt».

1. Har du programmert før? Hvis ja: hvilke språk eller miljøer?
2. Har du skrevet eller lest en SQL-spørring før?
3. Har du arbeidet med CSV, Excel, JSON, XML eller API-data?
4. Hvor trygg er du på binære tall? Skala 1–5.
5. Hvor trygg er du på å forklare forskjellen mellom en fil og en database? Skala 1–5.
6. Hvilke data bruker du selv hver dag som du tror ligger i en database?
7. Hva tror du en «primærnøkkel» er?
8. Hva tror du en «indeks» i en database gjør?
9. Har du opplevd feil med æ, ø, å, emoji eller andre tegn i et system? Beskriv gjerne ett eksempel uten å oppgi sensitiv informasjon.
10. Hva er ett spørsmål du håper emnet besvarer?

**10–17 minutter: sidemannssamtale.** I par skal studentene velge ett svar de er sikre på, ett de er usikre på, og ett eksempel fra hverdagen. Ikke be dem dele personlige detaljer.

**17–25 minutter: anonym oppsummering.** La studentene markere tre påstander med håndsopprekning eller digital avstemning: «Jeg har skrevet SQL før», «jeg har sett ødelagte tegn», og «jeg vet hva en indeks gjør». Samle tre spørsmål fra klassen.

**25–30 minutter: knytt resultatet til dagen.** Oppsummer uten å telle eller kommentere enkeltpersoner. For eksempel: «Mange har brukt CSV, men få har jobbet med indekser. Da bruker vi CSV som inngang og indekser som nytt begrep.» Marker spørsmålene som dere skal vende tilbake til senere.

---

## 01:00–01:20 — Tegn og filformater: hvorfor bytes må tolkes

### ASCII: et felles startpunkt, men ikke nok

ASCII ble utviklet for at maskiner fra ulike produsenter skulle kunne utveksle tekst. De opprinnelige 7-bit-mønstrene gir 128 posisjoner for blant annet engelske bokstaver, sifre, tegnsetting og kontrolltegn. [3]

```text
A   → desimal 65  → binært 01000001 → heksadesimalt 41
Z   → desimal 90  → binært 01011010 → heksadesimalt 5A
9   → desimal 57  → binært 00111001 → heksadesimalt 39
```

ASCII fungerer godt for enkel engelsk tekst, men rommer ikke alle bokstaver, skriftsystemer, matematikktegn eller emoji. Et viktig historisk poeng er at en datastandard aldri er «nøytral» når den utelater språk og tegn mennesker trenger.

### Unicode og UTF-8: tegnsett er ikke det samme som bytekoding

Forklar de to nivåene eksplisitt:

- **Unicode** angir identiteter for tegn, kalt kodepunkter. Eksempel: `å` har kodepunkt `U+00E5`.
- **UTF-8** er én måte å skrive Unicode-kodepunkter som bytes. Den er variabelbredde: hvert tegn bruker én til fire byte. ASCII-delen bevares uendret, slik at vanlig ASCII-tekst også er gyldig UTF-8. [4]

```text
Tekst:        å
Unicode:      U+00E5
UTF-8-byter:  C3 A5          (to byte, vist heksadesimalt)

Tekst:        😀
Unicode:      U+1F600
UTF-8-byter:  F0 9F 98 80    (fire byte)
```

Spør klassen: «Hvis et kolonnenavn har grensen `VARCHAR(10)`, betyr det ti tegn eller ti byte?» Det kommer an på DBMS og definisjon. Dette er grunnen til at utviklere må kjenne både tegn og koding. Praktisk hovedregel i nye systemer: velg UTF-8, deklarer kodingen ved grensesnitt, test med `æ`, `ø`, `å`, samiske tegn, arabisk, kinesisk og emoji når domenet kan inneholde dem.

### Tre filrepresentasjoner av de samme studentdataene

**1. Ren tekst / CSV**

```csv
student_id;navn;epost;emnekode
1001;Sølvi Øst;solvi@example.no;DAT100
1002;Amir Khan;amir@example.no;DAT100
```

Dette er enkelt å åpne og dele. Men programmet må selv vite at semikolon skiller felt, at første rad er overskrift, at `student_id` er et tall, og hvordan sitater eller semikolon inne i et navn håndteres.

**2. JSON**

```json
{
  "student_id": 1001,
  "navn": "Sølvi Øst",
  "epost": "solvi@example.no",
  "emner": ["DAT100"]
}
```

JSON kan beskrive nestede data tydelig og brukes mye i web-API-er. Samtidig er ikke JSON i seg selv et DBMS. Flere programmer som redigerer samme JSON-fil, må fremdeles løse samtidighet, validering, tilgang og gjenoppretting.

**3. DBMS-intern lagring**

Et DBMS lagrer normalt ikke bare en lesbar CSV-linje per rad. Det kan bruke binære sider, komprimering, indekser, katalogdata og endringslogg. Den logiske SQL-tabellen er derfor en avtale mellom brukeren og DBMS-et, ikke en påstand om nøyaktig fysisk byteoppsett.

---

## 01:20–01:30 — Sortering som bro mellom filer og databaser

Be fire frivillige holde kortene `42`, `17`, `8` og `32`. Spør: «Hvis dette er poster i en fil, hvordan finner jeg den minste? Hva hvis jeg vil vise dem i stigende rekkefølge?» La studentene flytte kortene til `8, 17, 32, 42`.

Vis deretter **innsettingssortering**. Algoritmen tar neste verdi og flytter den inn på riktig plass i den allerede sorterte delen. Dette passer godt som en håndgripelig introduksjon, selv om et DBMS bruker mer avanserte metoder for store datamengder.

```text
tall = [42, 17, 8, 32]
for i fra 1 til siste posisjon:
    nøkkel = tall[i]
    flytt større verdier ett hakk mot høyre
    legg nøkkel i den ledige posisjonen

[42, 17, 8, 32]
[17, 42, 8, 32]
[ 8, 17, 42, 32]
[ 8, 17, 32, 42]
```

Forklar at innsettingssortering i verste fall gjør omtrent \(n^2\) sammenligninger/flyttinger. Den er oversiktlig og kan være god på små eller nesten sorterte lister, men er ikke et godt generelt valg for millioner av rader. Ved store data brukes ofte en variant av flettesortering, og når hele datasettet ikke får plass i minnet brukes ekstern sortering: sorter deler, skriv mellomresultater og flett dem.

Knytt dette til databaser med to setninger:

1. `ORDER BY navn` kan få DBMS-et til å sortere et resultat når spørringen kjøres.
2. En **indeks** holder bestemte verdier i en søkbar struktur. Da kan DBMS-et ofte finne eller levere rader i ønsket rekkefølge uten å sortere hele tabellen hver gang. Indekser gjør imidlertid innsetting og oppdatering dyrere, fordi indeksen også må oppdateres.

---

## 01:40–02:05 — Historisk utvikling: lagring og databaser i kontekst

Fortell historien som en serie problemer som stadig kommer tilbake: «Hvordan lagrer vi mer? Hvordan finner vi raskere? Hvordan kan flere bruke data samtidig? Hvordan kan vi endre systemet uten å skrive alt på nytt?» Teknologien endrer seg, men spørsmålene består.

### 1950-tallet — Sekvensiell behandling og starten på direkte tilgang

Hullkort og magnetbånd var sentrale medier. Når data ligger på bånd, leses de i rekkefølge; et oppslag langt inne i materialet kan kreve at man passerer mye annet først. Filene var ofte tett knyttet til ett program og én arbeidsprosess.

IBM 305 RAMAC kom i 1956 og var den første datamaskinen med tilfeldig tilgjengelig disklager. Den lagret 5 millioner sifferkodede tegn med 7 bit per tegn, omtrent 5–10 MB, på magnetiske disker. Selv om kapasiteten virker svært liten nå, var gevinsten stor: man kunne nå en relevant del av dataene uten å lese alt foran. [5]

**Undervisningspoeng:** Spør: «Hva ville være vanskelig med å finne én kunde i én million poster hvis alt står på bånd? Hva forandres når vi kan hoppe til et relevant område på en disk?»

### 1960-tallet — Filbehandling, tegnstandard og hierarkiske databaser

Datasystemer ble brukt til lønn, lager, reservasjoner og store tekniske prosjekter. Mange løsninger bestod av egne, programspesifikke filer. Samme kundeopplysninger kunne ligge kopiert i lønnssystemet, fakturasystemet og lageret. Det skapte duplikater og risiko for motstridende data.

ASCII ble en felles utvekslingskode for tekst. Det gjorde at en `A` eller et linjeskift kunne representeres mer likt på tvers av maskiner, men tegnsettet var begrenset til 128 grunnposisjoner. [3]

IMS illustrerer den tidlige DBMS-epoken. Systemet ble tatt i bruk for å spore og versjonere millioner av deler i Apollo-programmet, og IBM lanserte IMS kommersielt i 1968. IMS organiserte data i en hierarkisk modell, altså som et tre. Det fungerte svært godt når tilgangsveiene var forutsigbare, men krevde spesialkunnskap og hardkodet navigasjon når spørsmålene endret seg. [6]

```text
Universitet
└── Fakultet
    └── Institutt
        └── Emne
            └── Påmelding
```

Treformen passer når hvert barn naturlig har én forelder. Den blir mindre fleksibel når en student skal ha mange emner og et emne mange studenter.

### 1970-tallet — Nettverk, relasjoner og SQL-idéen

Nettverksmodeller som CODASYL beskrev forbindelser mellom poster gjennom eksplisitte koblinger. De var mer fleksible enn rene trær, men programmet måtte fortsatt vite hvordan det skulle navigere fra post til post.

I 1970 publiserte Edgar F. Codd artikkelen *A Relational Model of Data for Large Shared Data Banks*. Han foreslo å beskrive data som relasjoner, det vil si tabeller, og å skjerme brukeren fra intern representasjon. [7] I stedet for å instruere systemet om den fysiske ruten til en post, kan brukeren uttrykke hva som ønskes.

IBM startet System R-prosjektet i 1973. Arbeidet bidro til SQL og til kostnadsbasert spørringsoptimalisering: DBMS-et vurderer flere mulige utførelsesplaner og velger en som anslås å koste minst. [8]

```sql
-- Hva ønskes: navnene på studentene i DAT100.
SELECT s.navn
FROM student AS s
JOIN pamelding AS p ON p.student_id = s.student_id
WHERE p.emnekode = 'DAT100';
```

Dette er **deklarativt**: SQL beskriver resultatet, ikke løkken, disklesingen eller sorteringen. DBMS-et velger hvordan spørringen utføres.

### 1980- og 1990-tallet — Relasjonelle systemer blir hverdagsteknologi

Relasjonelle DBMS-er ble utbredt for transaksjoner i virksomheter. Datamodellering med entiteter, relasjoner, nøkler og normalisering ga utviklere et felles språk. Samtidig ble klient–server-arkitektur og senere web-applikasjoner vanlige.

PostgreSQL-linjen viser at utviklingen ikke bare kom fra kommersielle produkter. Berkeley-prosjektet POSTGRES startet i 1986. I 1994 fikk etterfølgeren Postgres95 SQL-tolk, og i 1996 fikk prosjektet navnet PostgreSQL. [9] Det er et eksempel på at åpne systemer, forskningsideer og industri påvirker hverandre over tid.

### 2000-tallet — Nettet, distribusjon og NoSQL

Internett-tjenester fikk både større datamengder og flere ulike datatyper. Mange applikasjoner måtte skaleres over flere maskiner og regioner. Dette gjorde nøkkel/verdi-lagre, dokumentdatabaser, wide-column-systemer og grafdatabaser mer relevante i ulike nisjer.

NoSQL-bevegelsen vokste særlig fram sent på 2000-tallet. Google BigTable var en viktig inspirasjon for distribuert lagring, og MongoDB og CouchDB ble lansert i 2009. [10] Forklar at «NoSQL» ikke betyr «ingen struktur» eller «ingen transaksjoner». Det betyr at man ikke begrenser seg til den klassiske relasjonelle tabellmodellen og ofte velger andre avveininger.

Bruk tre kontraster:

- En **dokumentdatabase** kan passe en produktkatalog der egenskapene varierer mye mellom produkter.
- En **grafdatabase** kan passe nettverk av venner, avhengigheter eller anbefalinger.
- En **relasjonsdatabase** passer ofte godt når man trenger tydelige regler, sammenkoblinger og pålitelige transaksjoner, slik som påmelding, betaling eller lager.

### 2010-tallet til 2026 — Sky, flere datamodeller og AI-nære søk

I denne perioden har administrerte skytjenester, replikering på tvers av regioner, strømmedata og analyseplattformer gjort at «databasen» ofte er en del av et større økosystem. Mange virksomheter bruker flere datalagre samtidig: et transaksjonssystem, et analyseområde, søk og meldingskøer. Det kalles ofte polyglot persistence. Det er en designmulighet, ikke et mål i seg selv.

Et konkret 2026-eksempel er vektorsøk. En embedding er en ordnet rekke tall som representerer trekk ved tekst, bilde eller annet innhold. En database kan lagre disse tallene sammen med vanlige felt og finne nærliggende vektorer med for eksempel cosinusavstand. SQL Server 2025 dokumenterer `vector`-datatype, vektoravstandsfunksjoner og vektorindekser; eksakte søk skanner kandidatene, mens omtrentlige søk bytter litt nøyaktighet mot betydelig fart. [11]

Forklar begrensningen: Vektorsøk finner **likhet**, ikke sannhet. Et godt system trenger fortsatt klare kilder, tilgangsstyring, oppdateringsregler, evaluering og vanlige strukturerte data.

**Historisk hovedpoeng:** Ny teknologi erstatter sjelden alt gammelt over natten. Magnetbånd, stormaskiner, relasjonelle databaser, dokumentdatabaser og søkeindekser kan eksistere samtidig fordi de løser ulike problemer.

---

## 02:05–02:35 — Studentaktivitet 2: Fra CSV til enkel relasjonell modell

### Scenario dere deler ut eller viser

En studieadministrasjon har begynt med én fil:

```csv
navn;epost;emnekode;emnenavn;faglærer;semester
Sølvi Øst;solvi@example.no;DAT100;Introduksjon til databaser;Ada Lunde;H2026
Amir Khan;amir@example.no;DAT100;Introduksjon til databaser;Ada Lunde;H2026
Sølvi Øst;solvi@example.no;PRO100;Programmering;Lin Nygård;H2026
```

Systemet skal snart håndtere 20 000 studenter, flere ansatte som oppdaterer data samtidig, og påmelding/avmelding uten at historikken blir uklar.

### Oppgave til parene

**0–3 minutter: instruksjon.** Del studentene i par. Begge må kunne forklare parets forslag. Ett ark eller ett delt dokument per par er nok.

**3–15 minutter: modeller dataene.** Be paret svare på følgende:

1. Nevn minst tre problemer som kan oppstå hvis alt lagres i én CSV-fil.
2. Del opp dataene i minst tre tabeller. Gi hver tabell et navn, primærnøkkel og relevante felt.
3. Marker hvilke felt som er fremmednøkler.
4. Formuler én integritetsregel som DBMS-et bør håndheve.

**15–21 minutter: uttrykk et spørsmål.** Velg ett av spørsmålene og skriv det enten som naturlig språk eller enkel SQL:

- Hvilke emner er Sølvi Øst meldt på i H2026?
- Hvilke studenter er meldt på DAT100?
- Finn emner som foreløpig har ingen påmeldinger.

**21–26 minutter: koble til fysisk lagring.** Be paret sortere den første CSV-filen etter `emnekode` på papir. Spør deretter: «Hvis vi ofte spør etter studenter i DAT100, hva kan en indeks på `emnekode` bidra med?»

**26–30 minutter: rask plenumsdeling.** Velg to par med ulike, gyldige løsninger. Fokuser på begrunnelser, ikke på en identisk fasit.

### Veiledende løsningsskisse

En enkel relasjonell modell kan være:

```text
STUDENT(
  student_id PK,
  navn,
  epost UNIQUE
)

EMNE(
  emnekode PK,
  emnenavn,
  faglaerer
)

PAMELDING(
  student_id PK, FK → STUDENT.student_id,
  emnekode  PK, FK → EMNE.emnekode,
  semester  PK,
  meldt_pa_tidspunkt
)
```

Her er `PAMELDING` en koblingstabell for mange-til-mange-relasjonen. Den sammensatte primærnøkkelen hindrer at samme student får to identiske påmeldinger til samme emne i samme semester. Et DBMS kan også håndheve at en påmelding ikke peker på et studentnummer eller en emnekode som ikke finnes.

Et mulig svar på spørsmålet «Hvilke emner er Sølvi meldt på?» er:

```sql
SELECT e.emnekode, e.emnenavn, p.semester
FROM student AS s
JOIN pamelding AS p ON p.student_id = s.student_id
JOIN emne AS e ON e.emnekode = p.emnekode
WHERE s.navn = 'Sølvi Øst'
  AND p.semester = 'H2026';
```

Pek på en bevisst forenkling: I et ekte system er `navn` sjelden en sikker identifikator. To personer kan ha samme navn, og navn kan endres. Derfor brukes `student_id` som primærnøkkel.

---

## 02:35–02:52 — Hva et DBMS gjør, og hvorfor det er mer enn en filmappe

La studentene bruke påmeldingsmodellen til å knytte hver funksjon til et konkret problem.

**Skjema og metadata.** DBMS-et kjenner tabellnavn, kolonner, datatyper og relasjoner. Det kan avvise tekst der man forventer en dato, eller en påmelding til et emne som ikke finnes.

**Spørringer og optimalisering.** SQL uttrykker hva brukeren ønsker. DBMS-et velger en plan, for eksempel tabellskanning, indeksoppslag eller sammenkobling. Det er derfor spørringens form, datafordeling og indekser kan påvirke ytelse.

**Transaksjoner.** En transaksjon samler flere endringer til én logisk helhet. Ved emnepåmelding må systemet enten registrere både påmelding og eventuell kapasitetsendring, eller rulle tilbake. Introduser ACID som fire stikkord: atomisitet, konsistens, isolasjon og varighet. Ikke forvent full mestring nå; bruk det som et kart for senere temaer.

**Samtidighet.** To saksbehandlere eller nettlesere kan forsøke å ta siste ledige plass samtidig. DBMS-et må koordinere dette, ofte med låser eller fler-versjonskontroll, slik at data ikke blir inkonsistente.

**Indekser.** En indeks er mer som registeret i en bok enn som en ekstra kopi av hele boken. Den kan gjøre oppslag raskt, men bruker plass og må vedlikeholdes når data endres. Indekser oppstår ikke av magi; velg dem ut fra reelle spørringer.

**Sikkerhet, sikkerhetskopi og gjenoppretting.** Et DBMS kan gi roller forskjellige rettigheter, logge endringer og gjenopprette etter feil. Dette er vanligvis krevende å bygge korrekt rundt en samling løse filer.

Avslutt med spørsmålet: «Når er en fil nok?» Eksempler: en konfigurasjonsfil, et lite engangsuttrekk eller en enkel importfil. «Når er DBMS ofte nødvendig?» Når data deles, oppdateres ofte, må kunne spørres på flere måter, må tåle feil eller har viktige integritets- og tilgangskrav.

---

## 02:52–03:00 — Oppsummering og exit-ticket

Gjenta tre ideer i én setning hver:

1. Alt lagres som biter, men datamodellen gir bitene mening.
2. En database er ikke bare datafiler; DBMS-et tilbyr struktur, spørring, integritet, samtidighet og gjenoppretting.
3. Historien går fra sekvensiell lesing og fysisk navigasjon mot mer datauavhengige, distribuerte og spesialiserte datalagre, men gamle og nye løsninger lever side om side.

La studentene levere en anonym lapp eller et digitalt svar før de går:

1. Hvorfor kan `å` kreve flere byte enn `A` i UTF-8?
2. Nevn én fordel og én kostnad ved en indeks.
3. Hva er forskjellen mellom en primærnøkkel og en fremmednøkkel i påmeldingsmodellen?

Bruk svarene til å starte neste time med én misforståelse og ett godt eksempel fra studentene.

---

## Tavlenotater og vanlige misforståelser

**«Database» betyr ikke automatisk «SQL».** SQL og relasjonelle databaser er sentrale, men det finnes også dokument-, graf-, nøkkel/verdi- og wide-column-systemer. Valget må følge brukstilfellet.

**«NoSQL» betyr ikke «ingen regler».** Mange NoSQL-systemer har skjema-validering, indekser, replikering og transaksjoner. Forskjellen handler om datamodell og avveininger, ikke om fravær av orden.

**«UTF-8» er ikke et tegnsett.** Unicode beskriver tegn/kodepunkter; UTF-8 beskriver hvordan de kodes som byte.

**«Skyen» fjerner ikke databasearbeidet.** En administrert databasetjeneste kan redusere driftsarbeid, men datamodell, tilgang, kostnad, kvalitet og sikkerhetskopi er fremdeles designansvar.

**«En indeks gjør alt raskere.»** Indekser hjelper bestemte oppslag og sorteringsbehov, men kan senke skriveytelse og bruke lagring.

**«En rad er én fysisk linje.»** I en SQL-tabell er en rad en logisk post. Den fysiske plasseringen, komprimeringen og sidestørrelsen kan endres uten at SQL-spørringen endres.

---

## Begreper å kunne etter timen

**Bit og byte:** En bit er en binær verdi; én byte er åtte bit.  
**Koding:** En regel for å representere data som byte.  
**ASCII:** Tidlig 7-bit-koding for et begrenset tegnsett.  
**Unicode / UTF-8:** Unicode identifiserer tegn; UTF-8 skriver tegnene som en til fire byte.  
**Filformat:** Avtale om hvordan byte i én fil skal tolkes, for eksempel CSV eller JSON.  
**DBMS:** Programvare som administrerer data og leverer blant annet spørring, integritet, samtidighet og gjenoppretting.  
**Relasjonell modell:** Logisk modell som organiserer data i tabeller koblet med verdier/nøkler.  
**Primærnøkkel:** Felt eller feltkombinasjon som identifiserer én rad entydig.  
**Fremmednøkkel:** Felt som peker på en nøkkel i en annen tabell.  
**Indeks:** Søkestruktur som kan gi raskere oppslag og ordning av data.  
**Transaksjon:** En avgrenset arbeidsenhet som skal gjennomføres helt eller ikke i det hele tatt.  

## Referanser

[1]: https://www.uvm.edu/~cbcafier/cs2210/content/02_basics_of_architecture/stored_program.html "Stored program paradigm"

[2]: https://physics.nist.gov/cuu/Units/binary.html "NIST binary prefixes and byte definition"

[3]: https://www.computerhistory.org/timeline/1963/ "Computer History Museum timeline 1963"

[4]: https://www.unicode.org/faq/utf_bom.html "Unicode UTF and BOM FAQ"

[5]: https://www.ibm.com/history/ramac "IBM RAMAC history"

[6]: https://www.ibm.com/history/information-management-system "IBM Information Management Systems history"

[7]: https://dl.acm.org/doi/10.1145/362384.362685 "A relational model of data for large shared data banks"

[8]: https://www.ibm.com/history/relational-database "IBM relational database history"

[9]: https://www.postgresql.org/docs/current/history.html "A brief history of PostgreSQL"

[10]: https://www.mongodb.com/resources/basics/databases/nosql-explained "NoSQL databases explained"

[11]: https://learn.microsoft.com/en-us/sql/sql-server/ai/vectors?view=sql-server-ver17 "Vector search and vector indexes in SQL Database Engine"
