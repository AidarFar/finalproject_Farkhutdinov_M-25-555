import os
import logging
from logging.handlers import RotatingFileHandler

os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("valutatrade")
logger.setLevel(logging.INFO)

formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")

handler = RotatingFileHandler("logs/actions.log", maxBytes=5_000_000, backupCount=3)
handler.setFormatter(formatter)
logger.addHandler(handler)
