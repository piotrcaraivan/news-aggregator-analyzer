# src/utils/config_manager.py
from pathlib import Path
from typing import Any, Optional
import yaml

DEFAULT_CONFIG = {
    "db_path": "data/news.db",
    "theme": "dark",
    "scraping": {
        "headless": True,
        "concurrency": 2,
        "user_agent": "Mozilla/5.0"
    }
}

class ConfigManager:
    def __init__(self, path: Path | str = "config/settings.yaml"):
        self.path = Path(path)
        self._cfg = self._load()

    def _load(self) -> dict:
        if self.path.exists():
            with open(self.path, "r", encoding="utf-8") as f:
                data = yaml.safe_load(f) or {}
            # добиваем дефолтами отсутствующие ключи
            return self._merge(DEFAULT_CONFIG, data)
        return DEFAULT_CONFIG.copy()

    @staticmethod
    def _merge(base: dict, override: dict) -> dict:
        out = base.copy()
        for k, v in override.items():
            if isinstance(v, dict) and isinstance(out.get(k), dict):
                out[k] = ConfigManager._merge(out[k], v)
            else:
                out[k] = v
        return out

    def get(self, key: str, default: Optional[Any] = None) -> Any:
        # доступ через "a.b.c"
        cur = self._cfg
        for part in key.split("."):
            if not isinstance(cur, dict) or part not in cur:
                return default
            cur = cur[part]
        return cur

    @property
    def data(self) -> dict:
        return self._cfg
