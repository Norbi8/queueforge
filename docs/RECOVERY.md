# Biztonsági mentés és visszaállítás

Ez a dokumentum a QueueForge PostgreSQL adatbázisának biztonsági mentési és visszaállítási folyamatát ismerteti.

## Biztonsági mentés

A biztonsági mentés elkészítéséhez futtasd:

```bash
make backup
```

A parancs exportálja a PostgreSQL adatbázis tartalmát, majd egy időbélyeggel ellátott, gzip formátumú fájlba tömöríti azt a `backups/` könyvtárban.

## Visszaállítás

Az adatbázis visszaállításának lépései:

1. Indítsd el a Docker Compose környezetet:

   ```bash
   docker compose up -d
   ```

2. Állítsd vissza az adatbázist a kiválasztott biztonsági mentésből:

   ```bash
   make restore FILE=backups/<backup-file>.sql.gz
   ```

3. Ellenőrizd az adatbázis tartalmát:

   ```bash
   docker compose exec db psql -U queueforge -d queueforge -c 'SELECT count(*) FROM jobs;'
   ```

4. Futtasd a smoke tesztet egy új feladat beküldésével és feldolgozásával:

   ```bash
   make smoke
   ```

## Ellenőrzési követelmény

A visszaállítási eljárást a beadás előtt a hallgató saját környezetében is tes