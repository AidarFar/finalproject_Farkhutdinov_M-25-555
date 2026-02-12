import json
import os
from .config import ParserConfig

config = ParserConfig()

def load_history():
    if not os.path.exists(config.HISTORY_FILE_PATH):
        return {}
    try:
        with open(config.HISTORY_FILE_PATH, "r") as f:
            return json.load(f)
    except Exception:
        return {}

def save_history(history):
    os.makedirs(os.path.dirname(config.HISTORY_FILE_PATH), exist_ok=True)
    with open(config.HISTORY_FILE_PATH, "w") as f:
        json.dump(history, f, indent=2)

def load_rates():
    if not os.path.exists(config.RATES_FILE_PATH):
        return {"pairs": {}, "last_refresh": None}
    try:
        with open(config.RATES_FILE_PATH, "r") as f:
            data = json.load(f)
        # если файл пустой или не содержит ключей
        if "pairs" not in data:
            data["pairs"] = {}
        if "last_refresh" not in data:
            data["last_refresh"] = None
        return data
    except Exception:
        return {"pairs": {}, "last_refresh": None}

def save_rates(rates):
    os.makedirs(os.path.dirname(config.RATES_FILE_PATH), exist_ok=True)
    with open(config.RATES_FILE_PATH, "w") as f:
        json.dump(rates, f, indent=2)
