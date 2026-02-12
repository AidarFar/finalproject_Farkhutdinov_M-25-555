import json
from ..core.models import Portfolio, Wallet

class DatabaseManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def get_portfolio(self, user_id):
        with open("data/portfolios.json", "r") as f:
            portfolios = json.load(f)
        p = next((p for p in portfolios if p['user_id'] == user_id), None)
        if not p:
            p = {"user_id": user_id, "wallets": {}}
            portfolios.append(p)
        return Portfolio.from_dict(p)

    def save_portfolio(self, portfolio):
        with open("data/portfolios.json", "r") as f:
            portfolios = json.load(f)
        for i, p in enumerate(portfolios):
            if p['user_id'] == portfolio.user_id:
                portfolios[i] = portfolio.to_dict()
                break
        else:
            portfolios.append(portfolio.to_dict())
        with open("data/portfolios.json", "w") as f:
            json.dump(portfolios, f, indent=2)
