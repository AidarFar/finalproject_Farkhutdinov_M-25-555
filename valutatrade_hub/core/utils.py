def validate_currency_code(code: str):
    if not code or not code.isalpha() or not (2 <= len(code) <= 5):
        raise ValueError(f"Некорректный код валюты '{code}'")
    return code.upper()

def validate_amount(amount: float):
    if not isinstance(amount, (int, float)) or amount <= 0:
        raise ValueError("'amount' должен быть положительным числом")
    return float(amount)
