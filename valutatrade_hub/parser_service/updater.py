import time
from .api_clients import CoinGeckoClient, ExchangeRateApiClient
from .storage import load_history, save_history, load_rates, save_rates
from ..core.exceptions import ApiRequestError

class RatesUpdater:
    def __init__(self, clients=None):
        self.clients = clients or [CoinGeckoClient(), ExchangeRateApiClient()]

    def run_update(self, source=None):
        all_rates = {}
        history = load_history()
        errors = []
        total_count = 0

        for client in self.clients:
            client_name = client.__class__.__name__
            if source and source.lower() not in client_name.lower():
                continue  # пропускаем клиента, если указан фильтр
            try:
                rates = client.fetch_rates()
                all_rates.update(rates)
                total_count += len(rates)
                if rates:
                    first_source = next(iter(rates.values())).get("source", client_name)
                else:
                    first_source = client_name
                print(f"INFO: Fetched {len(rates)} rates from {first_source}")
            except ApiRequestError as e:
                errors.append(str(e))
                print(f"ERROR: Failed to fetch from {client_name}: {e}")

        timestamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        for pair, data in all_rates.items():
            id_ = f"{pair}_{timestamp}"
            history[id_] = {
                "id": id_,
                "from_currency": pair.split("_")[0],
                "to_currency": pair.split("_")[1],
                "rate": data["rate"],
                "timestamp": timestamp,
                "source": data.get("source", "unknown"),
                "meta": data.get("meta", {})
            }

        save_history(history)

        rates_cache = load_rates()
        for pair, data in all_rates.items():
            rates_cache["pairs"][pair] = {
                "rate": data["rate"],
                "updated_at": timestamp,
                "source": data.get("source", "unknown")
            }
        rates_cache["last_refresh"] = timestamp
        save_rates(rates_cache)

        if errors:
            print(f"Update completed with errors. Total rates updated: {total_count}")
        else:
            print(f"Update successful. Total rates updated: {total_count}. Last refresh: {timestamp}")
