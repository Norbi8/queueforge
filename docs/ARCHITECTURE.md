# Rendszerarchitektúra

A QueueForge egy aszinkron szövegfeldolgozó alkalmazás, amely FastAPI-alapú HTTP API-n keresztül fogadja a feldolgozási feladatokat.

A feladatok feldolgozása több komponens együttműködésével történik:

- **FastAPI:** HTTP API-t biztosít a feladatok beküldéséhez és állapotuk lekérdezéséhez.
- **PostgreSQL:** Tartósan tárolja a feladatokat, azok állapotát és a feldolgozás eredményét.
- **Redis:** Üzenetsorként tárolja a feldolgozásra váró feladatok azonosítóit.
- **Worker:** Lekéri a Redis sorából a feladatokat, elvégzi a szövegfeldolgozást, majd az eredményt és a végső állapotot elmenti a PostgreSQL adatbázisba.
- **Prometheus:** A rendszer metrikáinak gyűjtésére szolgál.
- **Grafana:** A monitoringadatok vizualizációját teszi lehetővé.

## Működési folyamat

```text
          Kliens
             |
             v
          FastAPI
          /     \
         v       v
    PostgreSQL  Redis
         ^       |
         |       v
         +----- Worker

    Prometheus ---- API metrikák
         |
         v
      Grafana
```

1. A kliens HTTP-kérésen keresztül beküld egy szövegfeldolgozási feladatot.
2. A FastAPI elmenti a feladatot a PostgreSQL adatbázisba.
3. A feladat azonosítója bekerül a Redis üzenetsorába.
4. A Worker lekéri és feldolgozza a feladatot.
5. A feldolgozás során megtörténik a szöveg normalizálása, a szavak és karakterek számának meghatározása, valamint a szöveg megfordítása.
6. A feldolgozás

## Infrastruktúra- és konfigurációkezelési döntések

A projekt helyi futtatási környezetét Docker Compose segítségével alakítottam ki. A szolgáltatások, hálózati kapcsolatok, környezeti változók és tartós adattárolás konfigurációja verziókövetett fájlokban található.

A Kubernetes környezetben Helm és Kustomize segítségével határozható meg az alkalmazás kívánt állapota. Az Argo CD a Git repositoryban tárolt konfiguráció alapján végzi a szinkronizációt.

A projekt nem igényel külön felhőalapú infrastruktúrát, ezért nem hoztam létre fizetős felhőszolgáltatásokat.

Az OpenTofu konfiguráció a környezet és a példányszám paraméterezését szemlélteti. Az Ansible playbook egy helyi könyvtár deklaratív létrehozására mutat példát.

Az OpenTofu és Ansible konfigurációkat nem teszteltem külön. A rendszer reprodukálhatósága elsősorban a Docker Compose és a Kubernetes telepítési konfigurációkra épül.