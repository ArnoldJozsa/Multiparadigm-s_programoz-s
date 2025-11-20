import requests                # HTTP kérések küldéséhez
from bs4 import BeautifulSoup  # HTML parsing (web scraping)
from .config import SCRAPE_URL # A scraping cél URL-je a .env-ből
from .logger import logger      # Logger a sikeres vagy sikertelen próbálkozásokhoz

# ---------------------------------------------------------
# Webscraping függvény
# Kapcsolódás a beadandóhoz:
# - Automatizált feladat / háttérfolyamat
# - Külső adatforrás feldolgozása (REST API lánc)
# ---------------------------------------------------------
def scrape_data():
    """Egyszerű scraping demonstráció."""
    try:
        # HTTP GET kérés az SCRAPE_URL-re, timeout 5 mp
        r = requests.get(SCRAPE_URL, timeout=5)

        # HTML feldolgozása BeautifulSoup-pal
        soup = BeautifulSoup(r.text, "html.parser")

        # Cím (title) kinyerése, ha nincs title, "N/A"
        title = soup.title.string if soup.title else "N/A"

        # Logolás: sikeres scraping
        logger.info(f"Scraping sikeres: {title}")

        # Visszatérési érték: a cím
        return title

    except Exception as e:
        # Hiba esetén logolás és visszatérési érték jelző sztring
        logger.error(f"Scraping hiba: {e}")
        return "scraping_error"
