from abc import ABC, abstractmethod
from .exceptions import CurrencyNotFoundError

class Currency(ABC):
    def __init__(self, code: str, name: str):
        code = code.upper()
        if not (2 <= len(code) <= 5) or " " in code:
            raise ValueError("Код валюты должен быть 2–5 символов без пробелов")
        if not name:
            raise ValueError("Имя валюты не может быть пустым")
        self.code = code
        self.name = name

    @abstractmethod
    def get_display_info(self) -> str:
        pass

class FiatCurrency(Currency):
    def __init__(self, code: str, name: str, issuing_country: str):
        super().__init__(code, name)
        self.issuing_country = issuing_country

    def get_display_info(self) -> str:
        return f"[FIAT] {self.code} — {self.name} (Issuing: {self.issuing_country})"

class CryptoCurrency(Currency):
    def __init__(self, code: str, name: str, algorithm: str, market_cap: float):
        super().__init__(code, name)
        self.algorithm = algorithm
        self.market_cap = market_cap

    def get_display_info(self) -> str:
        return f"[CRYPTO] {self.code} — {self.name} (Algo: {self.algorithm}, MCAP: {self.market_cap:.2e})"

currency_registry = {
    "USD": lambda: FiatCurrency("USD", "US Dollar", "United States"),
    "EUR": lambda: FiatCurrency("EUR", "Euro", "Eurozone"),
    "BTC": lambda: CryptoCurrency("BTC", "Bitcoin", "SHA-256", 1.12e12),
    "ETH": lambda: CryptoCurrency("ETH", "Ethereum", "Ethash", 4.5e11),
}

def get_currency(code: str) -> Currency:
    code = code.upper()
    if code not in currency_registry:
        raise CurrencyNotFoundError(code)
    return currency_registry[code]()
