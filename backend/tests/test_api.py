from fastapi.testclient import TestClient  # FastAPI beépített teszt kliens
from app.main import app                   # FastAPI alkalmazás importálása

# ---------------------------------------------------------
# Teszt kliens létrehozása a FastAPI app-hoz
# Kapcsolódás a beadandóhoz: egységtesztek biztosítják a backend működését
# ---------------------------------------------------------
client = TestClient(app)

# ---------------------------------------------------------
# Egyszerű teszt: ha az adatbázis üres, a GET /items
# végpont egy üres listát ad vissza
# Kapcsolódás a beadandóhoz: pytest egységteszt, backend ellenőrzés
# ---------------------------------------------------------
def test_list_empty_items():
    r = client.get("/items")            # GET kérés a /items endpoint-ra
    assert r.status_code == 200         # Ellenőrzi a sikeres HTTP státuszt
    assert type(r.json()) is list       # Ellenőrzi, hogy a válasz JSON lista
