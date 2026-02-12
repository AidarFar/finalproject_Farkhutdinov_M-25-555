from datetime import datetime
from hashlib import sha256
from .exceptions import InsufficientFundsError

class User:
    def __init__(self, user_id: int, username: str, hashed_password: str, salt: str, registration_date: str):
        self._user_id = user_id
        self._username = username
        self._hashed_password = hashed_password
        self._salt = salt
        self._registration_date = datetime.fromisoformat(registration_date)

    @property
    def user_id(self):
        return self._user_id

    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, value):
        if not value:
            raise ValueError("Имя пользователя не может быть пустым")
        self._username = value

    def get_user_info(self):
        return {
            "user_id": self._user_id,
            "username": self._username,
            "registration_date": self._registration_date.isoformat()
        }

    def change_password(self, new_password: str):
        if len(new_password) < 4:
            raise ValueError("Пароль должен быть не короче 4 символов")
        self._hashed_password = sha256((new_password + self._salt).encode()).hexdigest()

    def verify_password(self, password: str) -> bool:
        return sha256((password + self._salt).encode()).hexdigest() == self._hashed_password


class Wallet:
    def __init__(self, currency_code: str, balance: float = 0.0):
        self.currency_code = currency_code.upper()
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Баланс должен быть >= 0")
        self._balance = value

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("'amount' должен быть положительным числом")
        self._balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("'amount' должен быть положительным числом")
        if self._balance < amount:
            raise InsufficientFundsError(self._balance, amount, self.currency_code)
        self._balance -= amount

    def get_balance_info(self):
        return f"{self.currency_code}: {self._balance:.4f}"


class Portfolio:
    def __init__(self, user_id: int, wallets: dict = None):
        self._user_id = user_id
        self._wallets = wallets or {}

    @property
    def user_id(self):
        return self._user_id

    @property
    def wallets(self):
        return self._wallets.copy()

    def add_currency(self, currency_code: str):
        currency_code = currency_code.upper()
        if currency_code not in self._wallets:
            self._wallets[currency_code] = Wallet(currency_code)
        return self._wallets[currency_code]

    def get_wallet(self, currency_code: str):
        return self._wallets.get(currency_code)

    def get_total_value(self, exchange_rates: dict, base_currency="USD"):
        total = 0.0
        for code, wallet in self._wallets.items():
            key = f"{code}_{base_currency}"
            rate = exchange_rates.get(key, 1.0)
            total += wallet.balance * rate
        return total

    @classmethod
    def from_dict(cls, data: dict):
        wallets = {k: Wallet(k, v["balance"]) for k, v in data.get("wallets", {}).items()}
        return cls(data["user_id"], wallets)

    def to_dict(self):
        return {
            "user_id": self._user_id,
            "wallets": {k: {"balance": w.balance} for k, w in self._wallets.items()}
        }
