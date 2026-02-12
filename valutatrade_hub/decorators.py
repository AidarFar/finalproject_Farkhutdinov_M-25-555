from .logging_config import logger
from datetime import datetime

def log_action(action):
    def decorator(func):
        def wrapper(*args, **kwargs):
            user_id = kwargs.get("user_id", "unknown")
            currency = kwargs.get("currency_code", "")
            amount = kwargs.get("amount", 0)
            base = kwargs.get("base", "USD")
            timestamp = datetime.now().isoformat()
            try:
                result = func(*args, **kwargs)
                logger.info(f"{timestamp} {action} user_id='{user_id}' currency='{currency}' amount={amount} base='{base}' result=OK")
                return result
            except Exception as e:
                logger.info(f"{timestamp} {action} user_id='{user_id}' currency='{currency}' amount={amount} base='{base}' result=ERROR error_type={type(e).__name__} error_message={e}")
                raise
        return wrapper
    return decorator
