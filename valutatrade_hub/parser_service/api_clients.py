import os
import requests
from ..core.exceptions import ApiRequestError
from .config import ParserConfig

config = ParserConfig()  # создаём один экземпляр настроек

class BaseApiClient:
    def fetch_rates(self):
        raise NotImplementedError


class CoinGeckoClient(BaseApiClient):
    def fetch_rates(self):
        rates = {}
        ids = ",".join([config.CRYPTO_ID_MAP[c] for c in config.CRYPTO_CURRENCIES])
        url = f"{config.COINGECKO_URL}?ids={ids}&vs_currencies={config.BASE_CURRENCY.lower()}"
        try:
            resp = requests.get(url, timeout=config.REQUEST_TIMEOUT)
            resp.raise_for_status()
            data = resp.json()
            for code, coin_id in config.CRYPTO_ID_MAP.items():
                if coin_id in data:
                    rates[f"{code}_{config.BASE_CURRENCY}"] = {
                        "rate": data[coin_id][config.BASE_CURRENCY.lower()],
                        "source": "CoinGecko",
                        "meta": {"raw_id": coin_id}
                    }
            return rates
        except requests.RequestException as e:
            raise ApiRequestError(f"CoinGecko error: {e}")


class ExchangeRateApiClient(BaseApiClient):
    def fetch_rates(self):
        rates = {}
        if not config.EXCHANGERATE_API_KEY:
            raise ApiRequestError("ExchangeRate API key not set")
        url = f"{config.EXCHANGERATE_API_URL}/{config.EXCHANGERATE_API_KEY}/latest/{config.BASE_CURRENCY}"
        try:
            resp = requests.get(url, timeout=config.REQUEST_TIMEOUT)
            resp.raise_for_status()
            data = resp.json()
            if data.get("result") != "success":
                raise ApiRequestError(f"ExchangeRate API error: {data.get('error-type', 'unknown')}")
            for code in config.FIAT_CURRENCIES:
                if code in data["conversion_rates"]:
                    rates[f"{code}_{config.BASE_CURRENCY}"] = {
                        "rate": data["conversion_rates"][code],
                        "source": "ExchangeRate-API",
                        "meta": {}
                    }
            return rates
        except requests.RequestException as e:
            raise ApiRequestError(f"ExchangeRate-API error: {e}")
