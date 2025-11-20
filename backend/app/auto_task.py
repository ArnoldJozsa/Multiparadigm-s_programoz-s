import threading
import time
from datetime import datetime
from .scraping import scrape_data  # Saját modulból importáljuk a webscraping függvényt
from .logger import logger          # Saját logger modul a logoláshoz

# ---------------------------------------------------------
# Globális változó a legutóbbi automatizált feladat eredményének tárolására
# A Streamlit frontend ezen keresztül tudja lekérni az utolsó futás adatait
# A beadandó követelménye: automatizált feladat végrehajtása és eredmények vizualizálása
# ---------------------------------------------------------
latest_result = {
    "timestamp": None,      # Az utolsó futás időpontja
    "scraped_value": None   # Az utolsó lekért adat értéke
}

# ---------------------------------------------------------
# Háttérfeladat: webscraping vagy bármilyen automatizált feldolgozás
# Folyamatosan fut a háttérben külön szálon
# ---------------------------------------------------------
def background_task():
    while True:
        # Webscraping vagy más adatgyűjtés
        value = scrape_data()

        # Eredmény tárolása globális változóban
        latest_result["timestamp"] = datetime.now().isoformat()
        latest_result["scraped_value"] = value

        # Logolás: jelzi, hogy a háttérfolyamat lefutott és frissítette az adatot
        # A beadandó követelménye: hibakezelés/logolás
        logger.info("Háttérfolyamat frissítve")

        # Várakozás 60 másodpercig a következő futásig
        time.sleep(60)   # 60 mp-enként fut a háttérfeladat

# ---------------------------------------------------------
# Funkció a háttérszál indítására
# A szál daemon-ként fut, tehát a fő program leállításakor automatikusan megszűnik
# A beadandó követelménye: aszinkron vagy háttérfeladatok kezelése
# ---------------------------------------------------------
def start_background_loop():
    thread = threading.Thread(target=background_task, daemon=True)
    thread.start()  # A szál elindítása
