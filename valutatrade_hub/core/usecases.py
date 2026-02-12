import time
import json
import os
from uuid import uuid4

from .models import Portfolio
from .currencies import get_currency
from .exceptions import InsufficientFundsError, CurrencyNotFoundError, ApiRequestError
from ..decorators import log_action
from ..infra.database import DatabaseManager

db = DatabaseManager()


# =========================
# AUTH
# =========================

USERS_FILE = "data/users.json"

RATES_FILE = "data/rates.json"

def _load_users():
    if not os.path.exists(USERS_FILE):
        return {}

    with open(USERS_FILE, "r") as f:
        try:
            return json.load(f)
        except:
            return {}


def _save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)


def register(username, password):
    users = _load_users()

    if username in users:
        raise ValueError("Пользователь уже существует")

    user_id = str(uuid4())

    users[username] = {
        "user_id": user_id,
        "password": password
    }

    _save_users(users)
    return user_id


def login(username, password):
    users = _load_users()

    user = users.get(username)
    if not user:
        return None

    if user["password"] != password:
        return None

    return user["user_id"]


# =========================
# BUY
# =========================

@log_action("BUY")
def buy(user_id, currency_code, amount, base="USD"):
    if amount <= 0:
        raise ValueError("'amount' должен быть > 0")

    currency = get_currency(currency_code)

    portfolio = db.get_portfolio(user_id)

    wallet = portfolio.get_wallet(currency.code)
    if not wallet:
        wallet = portfolio.add_currency(currency.code)

    wallet.deposit(amount)

    db.save_portfolio(portfolio)
    return wallet.balance


# =========================
# SELL
# =========================

@log_action("SELL")
def sell(user_id, currency_code, amount, base="USD"):
    if amount <= 0:
        raise ValueError("'amount' должен быть > 0")

    currency = get_currency(currency_code)

    portfolio = db.get_portfolio(user_id)
    wallet = portfolio.get_wallet(currency.code)

    if not wallet:
        raise InsufficientFundsError(0, amount, currency.code)

    wallet.withdraw(amount)

    db.save_portfolio(portfolio)
    return wallet.balance


# =========================
# RATE
# =========================

def get_rate(from_code, to_code):
    from_code = from_code.upper()
    to_code = to_code.upper()
    key = f"{from_code}_{to_code}"

    try:
        with open(RATES_FILE, "r") as f:
            rates_cache = json.load(f)
    except FileNotFoundError:
        raise ApiRequestError("Локальный кеш курсов не найден. Выполните 'update-rates'.")

    pair_info = rates_cache.get("pairs", {}).get(key)
    if not pair_info:
        raise CurrencyNotFoundError(f"Курс для '{from_code}' -> '{to_code}' не найден в кеше.")

    return pair_info["rate"], pair_info["updated_at"]
