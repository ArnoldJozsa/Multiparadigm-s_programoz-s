from sqlalchemy.orm import Session
from . import crud, schemas

# ---------------------------------------------------------
# Backend szolgáltatás osztály az Item-ek kezelésére
# Kapcsolódás a beadandóhoz:
# - Objektumorientált szemlélet (OOP)
# - Moduláris réteg a CRUD logika és a FastAPI route-ok között
# ---------------------------------------------------------
class ItemService:
    def __init__(self, db: Session):
        # SQLAlchemy session példány, minden metódus ezt használja
        self.db = db

    # -----------------------------------------------------
    # Összes Item lekérése
    # Kapcsolódás a beadandóhoz: REST API GET /items
    # -----------------------------------------------------
    def list_items(self):
        return crud.get_items(self.db)

    # -----------------------------------------------------
    # Egy konkrét Item lekérése ID alapján
    # Kapcsolódás a beadandóhoz: REST API GET /items/{item_id}
    # -----------------------------------------------------
    def get(self, item_id: int):
        return crud.get_item(self.db, item_id)

    # -----------------------------------------------------
    # Új Item létrehozása
    # Kapcsolódás a beadandóhoz: REST API POST /items
    # -----------------------------------------------------
    def create(self, data: schemas.ItemCreate):
        return crud.create_item(self.db, data)

    # -----------------------------------------------------
    # Statisztika készítése az Item-ekből
    # Kapcsolódás a beadandóhoz: statisztika vizualizálása a Streamlit frontendben
    # -----------------------------------------------------
    def stats(self):
        return crud.get_stats(self.db)
