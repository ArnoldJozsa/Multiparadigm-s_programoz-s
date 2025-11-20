import os
from dotenv import load_dotenv  # A python-dotenv könyvtár betölti a .env fájl változóit

# ---------------------------------------------------------
# Környezeti változók betöltése a .env fájlból
# Ez lehetővé teszi az érzékeny adatok (pl. adatbázis URL, API kulcs) biztonságos tárolását
# A beadandó követelménye: konfiguráció kezelése környezeti változókkal
# ---------------------------------------------------------
load_dotenv()

# ---------------------------------------------------------
# Adatbázis URL beállítása
# Ha a .env-ben nincs definiálva, alapértelmezett SQLite fájl: local.db
# Használat: SQLAlchemy engine konfigurációjához
# ---------------------------------------------------------
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./local.db")

# ---------------------------------------------------------
# Webscraping URL beállítása
# Ha a .env-ben nincs definiálva, alapértelmezett: https://example.com
# Használat: háttérfolyamat (automatikus adatgyűjtés) számára
# ---------------------------------------------------------
SCRAPE_URL = os.getenv("SCRAPE_URL", "https://example.com")
