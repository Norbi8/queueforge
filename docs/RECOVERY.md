# Biztonsági mentés és visszaállítás

Ez a dokumentum a QueueForge PostgreSQL adatbázisának biztonsági mentési és visszaállítási folyamatát ismerteti.

## Biztonsági mentés

A mentés elkészítése:

```bash
mkdir -p backups
set -o pipefail
docker compose exec -T db pg_dump -U queueforge queueforge | gzip > backups/queueforge-$(date +%Y%m%d-%H%M%S).sql.gz
```

A parancs az adatbázis tartalmát egy időbélyeggel ellátott, tömörített fájlba menti.

A mentés épségének ellenőrzése:

```bash
gzip -t backups/queueforge-20261207-181358.sql.gz && echo "BACKUP OK"
```

## Visszaállítás

A visszaállítást külön tesztadatbázisban végeztem el, hogy az alkalmazás eredeti adatai ne sérüljenek.

```bash
docker compose exec -T db createdb -U queueforge queueforge_restore_test
```

A mentés visszaállítása:

```bash
gunzip -c backups/queueforge-20261207-181358.sql.gz | docker compose exec -T db psql -v ON_ERROR_STOP=1 -U queueforge -d queueforge_restore_test
```

## Felmerült probléma

Az első visszaállítás során az alábbi hibát kaptam:

```text
ERROR: unrecognized parameter "pg_attver"
```

A PostgreSQL verzióinak ellenőrzése után megvizsgáltam az adatbázis rendszerkatalógusát. A problémás paraméter mind a hét oszlopnál szerepelt.

Az eredeti mentés megtartása mellett létrehoztam egy külön SQL-fájlt, amelyből eltávolítottam a problémás utasításokat:

```bash
gunzip -c backups/queueforge-20261207-181358.sql.gz | sed '/^ALTER TABLE ONLY public.jobs ALTER COLUMN .* SET (pg_attver=[0-9]*);$/d' > backups/queueforge-restore-fixed.sql
```

Ezután egy új tesztadatbázisba állítottam vissza a javított mentést:

```bash
docker compose exec -T db createdb -U queueforge queueforge_restore_test_v2

docker compose exec -T db psql -v ON_ERROR_STOP=1 -U queueforge -d queueforge_restore_test_v2 < backups/queueforge-restore-fixed.sql
```

## Visszaállítás ellenőrzése

Az eredeti és a visszaállított adatbázis jobs táblájának tartalmát összehasonlítottam:

```bash
diff <(docker compose exec -T db psql -U queueforge -d queueforge -c "SELECT * FROM jobs ORDER BY id;") <(docker compose exec -T db psql -U queueforge -d queueforge_restore_test_v2 -c "SELECT * FROM jobs ORDER BY id;") && echo "RESTORE OK"
```

## Teszt eredménye

Tesztelés dátuma: 2026.12.07.

- A biztonsági mentés elkészítése sikeres.
- A mentési fájl épségének ellenőrzése sikeres.
- Mindhárom rekord visszaállítása sikeres.
- Az eredeti és a visszaállított tábla tartalma megegyezik.
- Az eredeti adatbázis változatlan maradt.

```text
BACKUP OK
RESTORE OK
```

A javított mentésből történő adat-helyreállítás sikeres volt. A pg_attver paraméter megjelenésének pontos oka nem ismert, ezért az alkalmazott megoldás kerülőmegoldásnak tekinthető.

A teszt az adatbázis tartalmának helyreállítását igazolja. Az alkalmazás visszaállított adatbázisra történő átállítása nem képezte a teszt részét.