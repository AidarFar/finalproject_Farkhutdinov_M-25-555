# valutatrade_hub/cli/interface.py

import sys
from datetime import datetime

from valutatrade_hub.core.usecases import buy, sell, get_rate, register, login
from valutatrade_hub.core.exceptions import InsufficientFundsError, CurrencyNotFoundError, ApiRequestError
from valutatrade_hub.parser_service.updater import RatesUpdater
from valutatrade_hub.parser_service.storage import load_rates


def print_help():
    print("""
Доступные команды:
  register --username <имя> --password <пароль>
  login --username <имя> --password <пароль>
  buy --currency <код> --amount <число>
  sell --currency <код> --amount <число>
  get-rate --from <код> --to <код>
  update-rates [--source <coingecko|exchangerate>]
  show-rates [--currency <код>] [--top <N>] [--base <код>]
  help
  exit
""")


def parse_args(command_line):
    """Простейший парсер аргументов вида --key value"""
    parts = command_line.strip().split()
    cmd = parts[0]
    args = {}
    key = None
    for part in parts[1:]:
        if part.startswith("--"):
            key = part[2:]
            args[key] = None
        else:
            if key:
                args[key] = part
                key = None
    return cmd, args


def main_loop():
    print("Добро пожаловать в платформу ValutaTrade!")
    user_session = None  # username текущего пользователя

    while True:
        try:
            command_line = input("> ").strip()
            if not command_line:
                continue

            cmd, args = parse_args(command_line)

            if cmd == "exit":
                print("Выход из приложения...")
                break

            elif cmd == "help":
                print_help()

            elif cmd == "register":
                username = args.get("username")
                password = args.get("password")
                if not username or not password:
                    print("Нужно указать --username и --password")
                    continue
                register(username, password)
                print(f"Пользователь '{username}' успешно зарегистрирован.")

            elif cmd == "login":
                username = args.get("username")
                password = args.get("password")
                if not username or not password:
                    print("Нужно указать --username и --password")
                    continue
                user_session = login(username, password)
                print(f"Вход выполнен. Пользователь: {username}")

            elif cmd == "buy":
                if not user_session:
                    print("Сначала выполните login")
                    continue
                currency = args.get("currency")
                amount = args.get("amount")
                if not currency or not amount:
                    print("Нужно указать --currency и --amount")
                    continue
                try:
                    amount = float(amount)
                    balance = buy(user_session, currency.upper(), amount)
                    print(f"Успешно куплено {amount} {currency.upper()}. Баланс: {balance}")
                except (ValueError, InsufficientFundsError, CurrencyNotFoundError) as e:
                    print(f"Ошибка: {e}")

            elif cmd == "sell":
                if not user_session:
                    print("Сначала выполните login")
                    continue
                currency = args.get("currency")
                amount = args.get("amount")
                if not currency or not amount:
                    print("Нужно указать --currency и --amount")
                    continue
                try:
                    amount = float(amount)
                    balance = sell(user_session, currency.upper(), amount)
                    print(f"Успешно продано {amount} {currency.upper()}. Баланс: {balance}")
                except (ValueError, InsufficientFundsError, CurrencyNotFoundError) as e:
                    print(f"Ошибка: {e}")

            elif cmd == "get-rate":
                from_code = args.get("from")
                to_code = args.get("to")
                if not from_code or not to_code:
                    print("Нужно указать --from и --to")
                    continue
                try:
                    rate, updated = get_rate(from_code.upper(), to_code.upper())
                    updated_str = datetime.strptime(updated, "%Y-%m-%dT%H:%M:%SZ").isoformat()
                    print(f"Курс {from_code.upper()} -> {to_code.upper()}: {rate} (обновлено: {updated_str})")
                except CurrencyNotFoundError as e:
                    print(f"Ошибка: {e}")
                except ApiRequestError as e:
                    print(f"Ошибка API: {e}")

            elif cmd == "update-rates":
                source = args.get("source")
                try:
                    updater = RatesUpdater()
                    updater.run_update(source=source)
                    print("Обновление курсов завершено успешно.")
                except ApiRequestError as e:
                    print(f"Ошибка при обновлении курсов: {e}")

            elif cmd == "show-rates":
                rates_cache = load_rates()
                if not rates_cache.get("pairs"):
                    print("Локальный кеш курсов пуст. Выполните 'update-rates'.")
                    continue
                filter_currency = args.get("currency")
                top_n = args.get("top")
                base = args.get("base")
                pairs = list(rates_cache["pairs"].items())

                if filter_currency:
                    pairs = [(pair, data) for pair, data in pairs if filter_currency.upper() in pair]

                if top_n:
                    try:
                        top_n = int(top_n)
                        pairs = sorted(pairs, key=lambda x: x[1]["rate"], reverse=True)[:top_n]
                    except ValueError:
                        print("Неверное значение --top")
                        continue

                if base:
                    pairs = [(pair, data) for pair, data in pairs if pair.endswith(base.upper())]

                print(f"Rates from cache (last_refresh: {rates_cache.get('last_refresh', 'unknown')}):")
                for pair, data in pairs:
                    print(f"- {pair}: {data['rate']} (обновлено: {data['updated_at']})")

            else:
                print(f"Неизвестная команда: {cmd}. Введите 'help' для списка команд.")

        except KeyboardInterrupt:
            print("\nВыход из приложения...")
            break
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")


def main():
    main_loop()


if __name__ == "__main__":
    main()
