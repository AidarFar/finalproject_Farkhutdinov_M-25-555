Вот полностью оформленный README.md для вашего проекта с видео, структурой, описанием и инструкциями:

# ValutaTrade — Платформа для торговли валютами

[![asciicast](https://asciinema.org/a/croHGxTiPUU8I5u8.svg)](https://asciinema.org/a/croHGxTiPUU8I5u8)

---

## Описание

ValutaTrade — это учебный проект платформы для симуляции и отслеживания торговли фиатными и криптовалютами.  
Платформа позволяет:

- Регистрировать и логиниться пользователям.
- Покупать и продавать валюты в своем портфеле.
- Получать актуальные курсы валют с кэшем.
- Обновлять курсы через внешние API (CoinGecko и ExchangeRate-API).
- Просматривать историю и текущие значения курсов.

Проект разделен на слои:

- **Core Service** — бизнес-логика и операции пользователя.
- **Parser Service** — обновление курсов валют через API.
- **CLI** — интерфейс командной строки для взаимодействия с системой.
- **Data** — JSON-хранилища для пользователей, портфелей и курсов.

---

## Структура проекта



finalproject_Farkhutdinov_M-25-555/
│
├── data/
│ ├── users.json
│ ├── portfolios.json
│ ├── rates.json
│ └── exchange_rates.json
│
├── valutatrade_hub/
│ ├── init.py
│ ├── logging_config.py
│ ├── decorators.py
│ ├── core/
│ │ ├── init.py
│ │ ├── currencies.py
│ │ ├── exceptions.py
│ │ ├── models.py
│ │ ├── usecases.py
│ │ └── utils.py
│ ├── infra/
│ │ ├── init.py
│ │ ├── settings.py
│ │ └── database.py
│ ├── parser_service/
│ │ ├── init.py
│ │ ├── config.py
│ │ ├── api_clients.py
│ │ ├── updater.py
│ │ ├── storage.py
│ │ └── scheduler.py
│ └── cli/
│ ├── init.py
│ └── interface.py
│
├── main.py
├── Makefile
├── poetry.lock
├── pyproject.toml
├── README.md
└── .gitignore


---

## Установка и запуск

1. **Клонировать проект:**

```bash
git clone https://github.com/AidarFar/finalproject_Farkhutdinov_M-25-555.git
cd finalproject_Farkhutdinov_M-25-555


Установить зависимости через Poetry:

poetry install


Запуск приложения:

poetry run python3 main.py


Вы попадете в интерактивный CLI:

Добро пожаловать в платформу ValutaTrade!
> help

Команды CLI
Команда	Описание
register --username <имя> --password <пароль>	Регистрация нового пользователя
login --username <имя> --password <пароль>	Вход в систему
buy --currency <код> --amount <число>	Купить валюту
sell --currency <код> --amount <число>	Продать валюту
get-rate --from <код> --to <код>	Узнать текущий курс
`update-rates [--source <coingecko	exchangerate>]`
show-rates [--currency <код>] [--top <N>] [--base <код>]	Просмотр актуальных курсов
help	Показать список команд
exit	Выход из приложения
Примеры команд
# Регистрация и вход
> register --username alice --password 1234
> login --username alice --password 1234

# Покупка и продажа валют
> buy --currency BTC --amount 0.05
> sell --currency BTC --amount 0.02

# Проверка курса
> get-rate --from BTC --to USD

# Обновление курсов
> update-rates
> update-rates --source coingecko

# Просмотр актуальных курсов
> show-rates
> show-rates --top 3
> show-rates --currency ETH

Видео демонстрация

Посмотреть интерактивное видео
:

Источник данных

Криптовалюты: CoinGecko API

Фиатные валюты: ExchangeRate-API

TTL кэша и пути к файлам настраиваются через ParserConfig и SettingsLoader.

Автор

Фархутдинов Айдар — студент группы M-25-555
Учебный проект по финтех-симуляции торговли валютами.
