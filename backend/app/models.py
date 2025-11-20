from sqlalchemy import Column, Integer, String  # SQLAlchemy oszlop típusok
from .database import Base                     # Alap osztály minden modelhez

# ---------------------------------------------------------
# Item modell az adatbázis táblához
# Kapcsolódás a beadandóhoz: objektumorientált szemlélet, SQLAlchemy ORM használata
# ---------------------------------------------------------
class Item(Base):
    __tablename__ = "items"  # Tábla neve az adatbázisban

    # -----------------------------------------------------
    # Primary key (azonosító)
    # index=True → gyorsabb keresés ID alapján
    # -----------------------------------------------------
    id = Column(Integer, primary_key=True, index=True)

    # -----------------------------------------------------
    # Item neve
    # Kapcsolódás a beadandóhoz: Pydantic ItemCreate / ItemRead sémákhoz
    # -----------------------------------------------------
    name = Column(String)

    # -----------------------------------------------------
    # Item értéke (numerikus)
    # Kapcsolódás a beadandóhoz: statisztika és vizualizáció Streamlit frontendben
    # -----------------------------------------------------
    value = Column(Integer)
