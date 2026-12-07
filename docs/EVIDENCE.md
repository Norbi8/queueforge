# Ellenőrzési napló – QueueForge

Ez a dokumentum a QueueForge projekt során elvégzett teszteket, ellenőrzéseket és azok eredményeit rögzíti.
##  ellenőrzött eredmények

| Ellenőrzés | Parancs / módszer | Eredmény |
|---|---|---|
| Kubernetes node | `kubectl get nodes` | A `desktop-control-plane` node Ready állapotú volt. |
| Kubernetes podok | `kubectl get pods -A` | A QueueForge, az Argo CD és a rendszer podjai Running állapotban voltak. |
| Kubernetes szolgáltatások | `kubectl get pods,svc -n queueforge` | A PostgreSQL, Redis és QueueForge API szolgáltatások elérhetők voltak. |
| API állapotellenőrzés | `curl http://localhost:8000/health` | Az API `{"status":"ok"}` választ adott. |
| Feladat beküldése | `POST /jobs` | A feladat sikeresen létrejött `queued` állapottal. |
| Aszinkron feldolgozás | `GET /jobs/2` | A feladat `completed` állapotba került, a feldolgozás eredménye elérhető volt. |
| Argo CD alkalmazás | `kubectl get applications -n argocd` | A `queueforge` alkalmazás Synced és Healthy állapotú volt. |
| Argo CD szinkronizáció | `kubectl describe application queueforge -n argocd` | A szinkronizáció sikeresen befejeződött. |
| Prometheus konfiguráció | `cat observability/prometheus.yml` | Az API `/metrics` végpontja és a Prometheus saját metrikái konfigurálva vannak. |

### Kubernetes végponttól végpontig tartó teszt

A következő folyamat sikeresen tesztelve lett:

1. Feladat beküldése a QueueForge API-n keresztül.
2. A feladat létrejött `queued` állapottal.
3. A worker aszinkron módon feldolgozta a feladatot.
4. A feladat állapotának újbóli lekérdezése.

### Docker Compose – automatizált smoke teszt 

A Docker image-ek gyorsítótár nélküli újraépítése után sikerült elindítani az összes szolgáltatást. Az újraépítés megoldotta az `appuser` felhasználó hiányával kapcsolatos indítási hibát.

A teljes feldolgozási folyamat ellenőrzéséhez az alábbi parancsot futtattam:

```bash
python scripts/smoke.py
```

Eredmény:

```text
health: {'status': 'ok'}
SMOKE OK
id: 3
status: completed
result: words=3; characters=21; reversed=tset ekoms egroFeueuQ
error: None
```

A teszt sikeresen ellenőrizte a feladat beküldését, feldolgozását és az eredmény lekérését.

### Automatizált Pytest tesztek 

A teszteket az API konténerén belül futtattam:

```bash
docker compose exec api python -m pytest -q -p no:cacheprovider
```

Eredmény:

```text
3 passed, 1 warning in 1.28s
```

Mindhárom teszt sikeresen lefutott. A Starlette függőségéhez kapcsolódó figyelmeztetés nem akadályozta a tesztek végrehajtását.

### Prometheus ellenőrzése

A Prometheus Targets felületén ellenőriztem az adatgyűjtés állapotát.

- prometheus: UP
- queueforge-api: UP
- API scrape idő: 2,695 ms
- Adatgyűjtési hiba: nincs

A következő metrikát kérdeztem le:

```promql
queueforge_jobs_submitted_total
```

A lekérdezés eredménye 1 volt, amely megfelel a korábban beküldött tesztfeladatnak.

Az ellenőrzés igazolja, hogy a Prometheus képes az alkalmazás metrikáinak gyűjtésére és lekérdezésére.


### Grafana dashboard 

A Grafanában a Prometheus adatforrás használatával létrehoztam a QueueForge Monitoring dashboardot.

A dashboard két panelt tartalmaz:

- Submitted Jobs – a beküldött feladatok száma.
- API Status – az API metrikavégpontjának elérhetősége.

Mindkét panel sikeresen megjelenítette a Prometheusból lekérdezett adatokat.

A dashboard konfigurációját JSON formátumban exportáltam az observability/grafana-dashboard.json fájlba, így később másik Grafana környezetbe is importálható.

### Adatbázismentés és visszaállítás 

A PostgreSQL adatbázisról pg_dump segítségével tömörített mentést készítettem.

A mentés épségének ellenőrzése:

```text
BACKUP OK
```

Az első visszaállítás során a PostgreSQL nem ismerte fel a pg_attver paramétert. Ellenőriztem a PostgreSQL-komponensek verzióit és az adatbázis rendszerkatalógusát.

Az eredeti mentés megtartása mellett készítettem egy külön SQL-fájlt, amelyből eltávolítottam a hét problémás ALTER TABLE utasítást. A paraméter megjelenésének pontos oka nem derült ki.

A javított mentést egy külön, üres tesztadatbázisba állítottam vissza.

A visszaállítás eredménye:

- Tábla és index létrehozása sikeres.
- Mindhárom rekord visszaállítása sikeres.
- A sequence értékének visszaállítása sikeres.
- Az eredeti és a visszaállított tábla tartalma megegyezik.

Az összehasonlítás eredménye:

```text
RESTORE OK
```

Az eredeti adatbázis a teszt során változatlan maradt.


### Gitleaks biztonsági ellenőrzés

A GitHub Actions keretében futtatott Gitleaks ellenőrzés két találatot jelzett a `k8s/base/secret.yaml` fájlban:

- generic-api-key
- kubernetes-secret-yaml

A találatok a helyi demonstrációs PostgreSQL-jelszóhoz kapcsolódnak, amely nem éles környezethez tartozó hozzáférési adat.

Megpróbáltam célzott kivételt létrehozni fingerprint, majd egyedi Gitleaks konfiguráció segítségével. Az ismételt CI-futtatások során ellenőriztem az eredményeket, azonban a találatok továbbra is megjelentek.

A sikertelen kivételkezelést eltávolítottam, a biztonsági ellenőrzést pedig aktívan hagytam. A Security job jelenleg emiatt sikertelen.

### Grafana dashboard ellenőrzése

A Grafana dashboard sikeresen megjelenítette a Prometheus által gyűjtött metrikákat.

Az ellenőrzés eredménye:

- API Status: UP
- Submitted Jobs: 1

A dashboard konfigurációját JSON-formátumban exportáltam az `observability/grafana-dashboard.json` fájlba. A működésről képernyőképet is készítettem.

![Grafana dashboard](grafana-dashboard.png)

## Reprodukálhatósági teszt

A projekt reprodukálhatóságát egy külön könyvtárba klónozott
repository segítségével ellenőriztem.

A környezeti konfigurációt az .env.example fájlból hoztam létre.
Az eredeti környezettel való portütközések elkerülése érdekében
a tesztkörnyezetben az API a 18080-as, a Prometheus a 19090-es,
a Grafana pedig a 13000-es portot használta.

### Végrehajtott ellenőrzések

- Docker Compose konfiguráció ellenőrzése: CONFIG OK.
- API és Worker image-ek újraépítése: sikeres.
- Új hálózat és volume-ok létrehozása: sikeres.
- Mind a hat szolgáltatás elindítása: sikeres.
- API, PostgreSQL és Redis állapota: healthy.

### Smoke teszt

A smoke tesztben a célportot 18080-ra módosítottam.

Eredmény:

- Health: ok
- Job ID: 1
- Status: completed
- Result: words=3; characters=21; reversed=tset ekoms egroFeueuQ
- Error: None

### Automatizált tesztek

A pytest futtatásának eredménye:

3 passed, 1 warning in 1.52s

A figyelmeztetés egy elavuló Starlette/AnyIO interfészhez kapcsolódik.

### Következtetés

A projekt frissen klónozott repositoryból sikeresen felépíthető
és futtatható. Az alkalmazás teljes szövegfeldolgozási folyamata
és az automatizált tesztek is sikeresen működtek.

A teszt meglévő Docker Engine használatával történt, de külön
konténerekkel, hálózattal és új volume-okkal. A build cache
használata engedélyezett volt.

A teszt végén a külön környezet mind a hat konténerét leállítottam.
Az eredeti környezetet nem kellett leállítani vagy módosítani.
