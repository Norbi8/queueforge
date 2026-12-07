# Felhasználói folyamatok

## 1. Feladat beküldése és eredményének lekérdezése

1. A kliens egy `POST /jobs` HTTP-kéréssel szövegfeldolgozási feladatot küld be.
2. Az API elmenti a feladatot a PostgreSQL adatbázisba, majd hozzáadja az azonosítóját a Redis üzenetsorához.
3. A kliens a `GET /jobs/{id}` végponton keresztül lekérdezheti a feladat állapotát.
4. A feladat a feldolgozás során a `queued`, majd a `processing` állapoton keresztül eljut a `completed` állapotba.
5. A befejezett feladat eredménye tartalmazza a szavak számát, a karakterek számát és a megfordított szöveget.

## 2. Legutóbbi feladatok listázása

A `GET /jobs` végpont visszaadja a legutóbbi 100 feladatot, azok aktuális állapotával együtt.

Ez lehetővé teszi a korábban beküldött feladatok áttekintését és állapotuk ellenőrzését.

## 3. Hibakezelés és helyreállítás

Ha a Redis üzenetsor nem érhető el, a feladat beküldése HTTP 503-as hibaválasszal tér vissza, és a rendszer a feladat rekordját sikertelen állapotúra állítja.

A függőség helyreállítása után a sikertelen feladat újra feldolgozásra küldhető a következő végpont segítségével:

`POST /jobs/{id}/retry`

Ha egy Worker feldolgozás közben leáll, a feladat `processing` állapotban maradhat.

Ebben az egyszerű demonstrációs rendszerben az operátori helyreállítás lépései:

1. A feladat állapotának visszaállítása `queued` értékre a PostgreSQL adatbázisban.
2. A feladat azonosítójának ismételt elhelyezése a Redis üzenetsorában.

Ez a helyreállítási eljárás manuális beavatkozást igényel.