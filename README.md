# QueueForge – DevOps beadandó

## A projekt bemutatása

A QueueForge egy aszinkron szövegfeldolgozó alkalmazás. A felhasználó HTTP API-n keresztül küldhet be szöveget, amelyet egy háttérben futó Worker dolgoz fel. A feldolgozás során az alkalmazás meghatározza a szavak és karakterek számát, valamint megfordítja a szöveget.

A feladatok és az eredmények PostgreSQL adatbázisban tárolódnak, a feldolgozási várakozási sor kezelését pedig Redis végzi.

## Felhasznált technológiák

- FastAPI – REST API
- PostgreSQL – tartós adattárolás
- Redis – feladatok sorba állítása
- Python Worker – háttérfeldolgozás
- Docker és Docker Compose – helyi futtatási környezet
- GitHub Actions – folyamatos integráció
- Trivy, Gitleaks és SBOM – biztonsági ellenőrzések
- Kubernetes, Helm és Kustomize – deklaratív telepítés
- Argo CD – GitOps
- Prometheus és Grafana – monitorozás
- OpenTofu és Ansible – infrastruktúra- és konfigurációkezelési példák

## Helyi futtatás

### Előfeltételek

- Git
- Docker Desktop Docker Compose támogatással
- Python 3.12 a smoke teszt helyi futtatásához

### Telepítés és indítás

```bash
git clone https://github.com/Norbi8/queueforge.git
cd queueforge
cp .env.example .env
docker compose up --build -d
```

A konténerek állapotának ellenőrzése:

```bash
docker compose ps
```

### Elérhető szolgáltatások

| Szolgáltatás | Elérhetőség |
|---|---|
| Swagger API dokumentáció | http://localhost:8080/docs |
| API health check | http://localhost:8080/health |
| API metrikák | http://localhost:8080/metrics |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

A Grafana helyi teszteléshez használható belépési adatai:

- Felhasználónév: admin
- Jelszó: admin-local-only

Ezek kizárólag helyi demonstrációs célra szolgálnak.

## Az alkalmazás használata

Új feldolgozási feladat beküldése:

```bash
curl -X POST http://localhost:8080/jobs -H 'Content-Type: application/json' -d '{"text":"Hello DevOps world"}'
```

Feladatok listázása:

```bash
curl http://localhost:8080/jobs
```

Egy adott feladat lekérdezése:

```bash
curl http://localhost:8080/jobs/1
```

Az 1-es azonosító helyett a beküldéskor kapott azonosítót kell használni.

A feladat a feldolgozás során queued, processing, majd completed állapotba kerül. Sikertelen feldolgozás esetén failed állapotot kaphat.

## Automatizált tesztelés

A Pytest tesztek futtatása az API konténerén belül:

```bash
docker compose exec api python -m pytest -q -p no:cacheprovider
```

A teljes feldolgozási folyamat ellenőrzése:

```bash
python scripts/smoke.py
```

A smoke teszt ellenőrzi az API elérhetőségét, egy feladat beküldését, feldolgozását és az eredmény lekérését.

A GitHub Actions konfigurációi a .github/workflows/ könyvtárban találhatók.

## Kubernetes és GitOps

A projekt Kubernetes telepítési konfigurációkat is tartalmaz.

- A k8s/ könyvtárban találhatók a Kustomize konfigurációk.
- A helm/ könyvtár tartalmazza a Helm chartot.
- A gitops/ könyvtár tartalmazza az Argo CD konfigurációt.

A Kubernetes környezetben az API, a Worker, a PostgreSQL és a Redis külön komponensként fut.

A Kubernetes telepítés és az Argo CD szinkronizáció ellenőrzésének eredményei az EVIDENCE.md dokumentumban találhatók.

## Monitorozás

A Prometheus 15 másodpercenként gyűjti az API metrikáit.

A Grafanában létrehozott QueueForge Monitoring dashboard két panelt tartalmaz:

- Submitted Jobs – beküldött feladatok száma.
- API Status – az API metrikavégpontjának elérhetősége.

A Grafana dashboard importálható az alábbi fájlból:

```text
observability/grafana-dashboard.json
```

Az importáláshoz a Grafana Dashboards menüjében az Import lehetőséget kell választani, majd megadni a JSON-fájlt és kiválasztani a Prometheus adatforrást.

A Prometheus adatforrás címe a Docker Compose környezetben:

```text
http://prometheus:9090
```

## Naplózás

A szolgáltatások naplói a Docker Compose segítségével tekinthetők meg:

```bash
docker compose logs --tail=100 api
docker compose logs --tail=100 worker
```

## Biztonsági mentés és helyreállítás

A PostgreSQL adatbázis mentése:

```bash
mkdir -p backups
set -o pipefail
docker compose exec -T db pg_dump -U queueforge queueforge | gzip > backups/queueforge-$(date +%Y%m%d-%H%M%S).sql.gz
```

A visszaállítást külön tesztadatbázisban ellenőriztem. A teszt során felmerült problémát, annak megoldását és a visszaállítás ellenőrzését a [RECOVERY.md](docs/RECOVERY.md) dokumentum tartalmazza.

Az adatbázismentések és a helyi .env fájl nem részei a Git repositorynak.

## Helyi környezet leállítása

```bash
docker compose down
```

A parancs leállítja a szolgáltatásokat, de megtartja a tartós adatokat.

## Repository felépítése

| Könyvtár | Tartalom |
|---|---|
| app/ | API, adatbázismodellek és Worker |
| tests/ | Automatizált tesztek |
| scripts/ | Ellenőrző szkriptek |
| .github/workflows/ | CI és biztonsági ellenőrzések |
| k8s/ | Kubernetes és Kustomize konfigurációk |
| helm/ | Helm chart |
| gitops/ | Argo CD konfiguráció |
| iac/ | Infrastruktúra-kezelési példa |
| ansible/ | Konfigurációkezelési példa |
| observability/ | Prometheus és Grafana konfiguráció |
| docs/ | Projektdokumentáció és tesztelési bizonyítékok |

## Dokumentáció

- [Architektúra](docs/ARCHITECTURE.md)
- [Felhasználói folyamatok](docs/USER_FLOWS.md)
- [Tesztelési bizonyítékok](docs/EVIDENCE.md)
- [Biztonsági mentés és helyreállítás](docs/RECOVERY.md)
- [SLI és SLO](docs/SLI_SLO.md)
- [AI-használat](docs/AI_USAGE.md)

## Korlátozások

A QueueForge oktatási célra készült, nem éles környezetben történő használatra.

Az alkalmazás nem rendelkezik felhasználói hitelesítéssel, és a helyi környezet demonstrációs hozzáférési adatokat használ.

Az OpenTofu és Ansible konfigurációk egyszerű példák, teljes körű infrastruktúra-automatizálást nem valósítanak meg.

A Grafana dashboard JSON-fájlból manuálisan importálható.

Az SLO dokumentumban meghatározott értékek célkitűzések, nem hosszú távú méréssel igazolt eredmények.