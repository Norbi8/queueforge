# Szolgáltatási szint mutatók és célkitűzések (SLI / SLO)

Ez a dokumentum a QueueForge rendszer megbízhatóságának és teljesítményének mérésére szolgáló mutatókat, valamint az elvárt célértékeket ismerteti.

## Szolgáltatási szint mutatók (SLI)

- **Rendelkezésre állás (Availability SLI):** A mérési időszak alatt sikeres `/health` HTTP-válaszok aránya az összes `/health` kéréshez viszonyítva.

- **Feladatbeküldés (Submission SLI):** A sikeresen elfogadott `POST /jobs` kérések (HTTP 201) aránya az összes érvényes feladatbeküldési kísérlethez viszonyítva.

- **Feldolgozás (Processing SLI):** A `completed` állapotba kerülő feladatok aránya az adott mérési időszakban beküldött összes feladathoz viszonyítva.

## Kezdeti szolgáltatási szint célkitűzések (SLO)

A kurzus keretében bemutatott rendszer kezdeti célértékei:

| Mutató | Célérték |
|---|---|
| Rendelkezésre állás | Legalább 99% egy 7 napos megfigyelési időszak alatt |
| Feldolgozás | Az elfogadott feladatok legalább 95%-a 60 másodpercen belül fejeződjön be, alacsony tesztterhelés mellett |

## Prometheus metrikák

Az API a `/metrics` végponton teszi elérhetővé a `queueforge_jobs_submitted_total` metrikát, amely a beküldött feladatok számát követi.

A Prometheus jelenlegi alapkonfigurációja ezt a végpontot 15 másodpercenként kérdezi le.

## Megjegyzések

A dokumentumban szereplő SLO-értékek kezdeti célkitűzések, nem ténylegesen mért eredmények.

A célértékek teljesülését csak megfelelő mérési időszak és valós mérési adatok alapján lehet igazolni. A beadandóban nem szabad teljesített célként feltüntetni őket, amíg a szükséges mérések nem történtek meg.