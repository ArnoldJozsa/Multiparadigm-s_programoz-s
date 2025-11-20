import pytest
from app import crud, schemas                # CRUD függvények és Pydantic sémák importálása
from app.database import SessionLocal, Base, engine  # Adatbázis session és Base osztály

# ---------------------------------------------------------
# Pytest fixture az adatbázis session létrehozására tesztekhez
# Kapcsolódás a beadandóhoz: egységtesztek, izolált adatbázis műveletek
# ---------------------------------------------------------
@pytest.fixture
def db():
    Base.metadata.create_all(bind=engine)  # Táblák létrehozása tesztelés előtt
    session = SessionLocal()               # Új SQLAlchemy session létrehozása
    yield session                          # Fixture visszaadja a session-t a teszteknek
    session.close()                         # Session lezárása a teszt után

# ---------------------------------------------------------
# Paraméterezett teszt: több Item létrehozása és ellenőrzése
# Kapcsolódás a beadandóhoz:
# - @pytest.mark.parametrize használata a követelmények szerint
# - CRUD create funkció tesztelése
# ---------------------------------------------------------
@pytest.mark.parametrize("name,value", [
    ("A", 10),
    ("B", 20),
    ("C", 30),
])
def test_create_items(db, name, value):
    # Új item létrehozása a CRUD függvénnyel
    item = crud.create_item(db, schemas.ItemCreate(name=name, value=value))
    
    # Ellenőrzés: a visszakapott item mezői megegyeznek a paraméterekkel
    assert item.name == name
    assert item.value == value
