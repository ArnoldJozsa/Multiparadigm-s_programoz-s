from fastapi import FastAPI, Depends, HTTPException  # FastAPI web framework
from .database import Base, engine, get_db           # Adatbázis réteg: modellek, engine, session dependency
from sqlalchemy.orm import Session                   # SQLAlchemy session típus
from .schemas import ItemCreate, ItemRead, AutoTaskResult  # Pydantic sémák a request/response-hoz
from .services import ItemService                    # Backend logika (CRUD, statisztika)
from .auto_task import start_background_loop, latest_result  # Háttérfeladat és legutolsó eredmény
from .logger import logger                            # Logger a backend folyamatokhoz

# ---------------------------------------------------------
# Adatbázis tábla létrehozása, ha még nem létezik
# Kapcsolódás a beadandóhoz: SQLAlchemy ORM, moduláris adatbázis réteg
# ---------------------------------------------------------
Base.metadata.create_all(bind=engine)

# ---------------------------------------------------------
# FastAPI alkalmazás létrehozása
# Kapcsolódás a beadandóhoz: REST API backend
# ---------------------------------------------------------
app = FastAPI(title="Mikroszerviz Beadandó Backend")

# ---------------------------------------------------------
# Háttérfeladat indítása külön szálon
# Kapcsolódás a beadandóhoz: automatizált háttérfolyamat, aszinkron feldolgozás
# ---------------------------------------------------------
start_background_loop()

# ---------------------------------------------------------
# Gyökér route ("/")
# Egyszerű visszajelzés, hogy a backend fut
# Kapcsolódás a beadandóhoz: opcionális, felhasználói tájékoztatás
# ---------------------------------------------------------
@app.get("/")
def read_root():
    return {"message": "Mikroszerviz Backend fut!"}

# ---------------------------------------------------------
# GET /items
# Összes Item lekérése az adatbázisból
# Kapcsolódás a beadandóhoz: REST API, CRUD lista endpoint
# ---------------------------------------------------------
@app.get("/items", response_model=list[ItemRead])
def list_items(db: Session = Depends(get_db)):
    return ItemService(db).list_items()

# ---------------------------------------------------------
# GET /items/{item_id}
# Egy konkrét Item lekérése ID alapján
# Ha nem található, 404 hibát ad vissza
# Kapcsolódás a beadandóhoz: REST API, CRUD részletek endpoint
# ---------------------------------------------------------
@app.get("/items/{item_id}", response_model=ItemRead)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = ItemService(db).get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

# ---------------------------------------------------------
# POST /items
# Új Item létrehozása az adatbázisban
# Kapcsolódás a beadandóhoz: REST API, CRUD create endpoint
# ---------------------------------------------------------
@app.post("/items", response_model=ItemRead)
def create_item(data: ItemCreate, db: Session = Depends(get_db)):
    return ItemService(db).create(data)

# ---------------------------------------------------------
# GET /stats
# Statisztikai adatok lekérése az Item-ekből
# Kapcsolódás a beadandóhoz: statisztika megjelenítése Streamlit frontendben
# ---------------------------------------------------------
@app.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    return ItemService(db).stats()

# ---------------------------------------------------------
# GET /auto/latest
# Az automatizált háttérfolyamat utolsó eredményének lekérése
# Kapcsolódás a beadandóhoz: automatizált feladatok vizualizációja
# ---------------------------------------------------------
@app.get("/auto/latest", response_model=AutoTaskResult)
def get_auto_result():
    return latest_result
