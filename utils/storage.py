import json
import os

_DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
WATCHLIST_FILE = os.path.join(_DATA_DIR, "watchlist.json")


def load_watchlist() -> list:
    os.makedirs(_DATA_DIR, exist_ok=True)
    if os.path.exists(WATCHLIST_FILE):
        with open(WATCHLIST_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_watchlist(lst: list) -> None:
    os.makedirs(_DATA_DIR, exist_ok=True)
    with open(WATCHLIST_FILE, "w", encoding="utf-8") as f:
        json.dump(lst, f, ensure_ascii=False)
