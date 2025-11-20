from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from .config import DATABASE_URL  # A .env vagy config fájlból jövő adatbázis URL

# ---------------------------------------------------------
# SQLAlchemy engine létrehozása az adatbázishoz
# Kapcsolódás a beadandóhoz: adatbázis réteg konfigurálása, moduláris szerkezet
# connect_args={"check_same_thread": False} → SQLite specifikus beállítás
# ---------------------------------------------------------
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# ---------------------------------------------------------
# Session factory létrehozása
# SessionLocal minden adatbázis-művelethez új session-t ad
# autoflush=False, autocommit=False → explicit commit szükséges a mentéshez
# Kapcsolódás a beadandóhoz: CRUD és tranzakció kezelés
# ---------------------------------------------------------
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# ---------------------------------------------------------
# Alap osztály minden SQLAlchemy modellekhez
# Kapcsolódás a beadandóhoz: objektumorientált szemlélet az adatmodellekhez
# ---------------------------------------------------------
Base = declarative_base()

# ---------------------------------------------------------
# Függvény az adatbázis session kezelésére FastAPI dependency-ként
# Használat: Depends(get_db) a route-okban
# Kapcsolódás a beadandóhoz: moduláris architektúra, backend REST API
# ---------------------------------------------------------
def get_db():
    db = SessionLocal()  # Új session létrehozása
    try:
        yield db          # Yield, hogy FastAPI dependency-ként lehessen használni
    finally:
        db.close()        # Session lezárása a használat után
