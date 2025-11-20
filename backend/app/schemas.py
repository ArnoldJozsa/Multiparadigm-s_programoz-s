from pydantic import BaseModel  # Pydantic alap osztály a validációhoz és adatmodellezéshez

# ---------------------------------------------------------
# Alap Pydantic modell az Item-hez
# Kapcsolódás a beadandóhoz: adatok validálása, REST API request/response
# ---------------------------------------------------------
class ItemBase(BaseModel):
    name: str   # Item neve
    value: int  # Item értéke

# ---------------------------------------------------------
# Item létrehozásához használt séma
# Kapcsolódás a beadandóhoz: POST /items request validációja
# ---------------------------------------------------------
class ItemCreate(ItemBase):
    pass  # Nincs extra mező, örökli az ItemBase mezőit

# ---------------------------------------------------------
# Item lekérdezéséhez / visszaadásához használt séma
# Kapcsolódás a beadandóhoz: GET /items, /items/{id} response
# ---------------------------------------------------------
class ItemRead(ItemBase):
    id: int  # Egyedi azonosító a válaszban

    class Config:
        orm_mode = True  # Lehetővé teszi SQLAlchemy modellekből történő automatikus konverziót Pydantic modellekbe

# ---------------------------------------------------------
# Automatizált háttérfeladat eredményének sémája
# Kapcsolódás a beadandóhoz: GET /auto/latest response
# ---------------------------------------------------------
class AutoTaskResult(BaseModel):
    timestamp: str       # Az utolsó futás időbélyege
    scraped_value: str   # Lekért érték a háttérfolyamatból
