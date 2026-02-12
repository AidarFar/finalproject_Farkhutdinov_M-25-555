import json

class SettingsLoader:
    _instance = None

    def __new__(cls, config_path="data/config.json"):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._config_path = config_path
            cls._instance.reload()
        return cls._instance

    def reload(self):
        try:
            with open(self._config_path, "r", encoding="utf-8") as f:
                self._data = json.load(f)
        except FileNotFoundError:
            self._data = {}

    def get(self, key, default=None):
        return self._data.get(key, default)
