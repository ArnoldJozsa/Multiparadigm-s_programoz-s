from sqlalchemy.orm import Session  # SQLAlchemy Session az adatbázis műveletekhez
from . import models, schemas       # Saját modulok: adatmodellek és Pydantic sémák

# ---------------------------------------------------------
# Lista lekérése az összes Item-ről az adatbázisból
# Kapcsolódás a beadandóhoz: objektumorientált és CRUD műveletek
# ---------------------------------------------------------
def get_items(db: Session):
    return db.query(models.Item).all()  # SQLAlchemy query: minden Item lekérése

# ---------------------------------------------------------
# Egy konkrét Item lekérése ID alapján
# Ha nincs találat, None-t ad vissza
# Kapcsolódás a beadandóhoz: REST API endpoint /items/{item_id} működéséhez
# ---------------------------------------------------------
def get_item(db: Session, item_id: int):
    return db.query(models.Item).filter(models.Item.id == item_id).first()

# ---------------------------------------------------------
# Új Item létrehozása az adatbázisban
# Kapcsolódás a beadandóhoz: REST API POST /items és CRUD logika
# ---------------------------------------------------------
def create_item(db: Session, item: schemas.ItemCreate):
    db_item = models.Item(name=item.name, value=item.value)  # Új SQLAlchemy objektum
    db.add(db_item)       # Hozzáadás a session-höz
    db.commit()           # Mentés az adatbázisba
    db.refresh(db_item)   # Frissíti az objektumot az adatbázisból kapott ID-vel
    return db_item        # Visszaadja a létrehozott item objektumot

# ---------------------------------------------------------
# Statisztika készítése az Item-ekből
# Kapcsolódás a beadandóhoz: statisztika megjelenítése Streamlit frontendben
# ---------------------------------------------------------
def get_stats(db: Session):
    items = get_items(db)  # Lekérjük az összes item-et
    return {
        "count": len(items),  # Összes item száma
        "data": [             # Lista név-érték párokkal a vizualizációhoz
            {"name": i.name, "value": i.value}
            for i in items
        ]
    }
