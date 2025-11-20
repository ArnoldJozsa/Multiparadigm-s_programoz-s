import logging  # Python beépített logging modul

# ---------------------------------------------------------
# Alap logging konfiguráció
# Kapcsolódás a beadandóhoz: hibakezelés és logolás
# - level=logging.INFO → csak INFO és magasabb szintű üzenetek jelennek meg
# - format → üzenet formátuma: időbélyeg | szint | üzenet
# ---------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

# ---------------------------------------------------------
# Saját logger objektum létrehozása a backend számára
# Használat: logger.info(), logger.error(), logger.debug() stb.
# Kapcsolódás a beadandóhoz: backend folyamatok (pl. háttérfeladat) logolása
# ---------------------------------------------------------
logger = logging.getLogger("backend")
