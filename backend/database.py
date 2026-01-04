import json
import os
from typing import List, Dict, Any, Optional


DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
PRODUCTS_FILE = os.path.join(DATA_DIR, "products.json")
HISTORY_FILE = os.path.join(DATA_DIR, "history.json")
LIST_FILE = os.path.join(DATA_DIR, "list.json")

def _load_json(filepath: str, default: Any) -> Any:
    if not os.path.exists(filepath):
        return default
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except Exception:
        return default

def _save_json(filepath: str, data: Any):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w") as f:
        json.dump(data, f, indent=4)

# --- Public API ---

def load_products() -> Dict[str, Any]:
    default_products = {
        "white bread": {"category": "bakery", "healthier_alt": "brown bread"},
        "soda": {"category": "beverage", "healthier_alt": "fresh juice or water"},
        "chips": {"category": "snack", "healthier_alt": "nuts or popcorn"},
        "candy": {"category": "snack", "healthier_alt": "fruit"},
        "whole milk": {"category": "dairy", "healthier_alt": "skim milk or almond milk"},
    }
    return _load_json(PRODUCTS_FILE, default_products)

def load_history() -> List[Dict[str, Any]]:
    return _load_json(HISTORY_FILE, [])

def save_history(history: List[Dict[str, Any]]):
    _save_json(HISTORY_FILE, history)

def add_to_history(item_name: str, purchase_date: str, expiry_date: str):
    history = load_history()
    history.append({
        "item": item_name,
        "date": purchase_date,
        "expiry": expiry_date
    })
    save_history(history)

# --- List Management ---

def load_list() -> List[Dict[str, Any]]:
    # [{"id": 1, "item": "milk", "added_at": "..."}]
    return _load_json(LIST_FILE, [])

def save_list(items: List[Dict[str, Any]]):
    _save_json(LIST_FILE, items)

def add_item_to_list(item_name: str) -> List[Dict[str, Any]]:
    items = load_list()
    # Check if already exists
    if any(i['item'].lower() == item_name.lower() for i in items):
        return items
        
    new_id = max([i['id'] for i in items], default=0) + 1
    items.append({"id": new_id, "item": item_name})
    save_list(items)
    return items

def remove_item_from_list(item_id: int) -> List[Dict[str, Any]]:
    items = load_list()
    items = [i for i in items if i['id'] != item_id]
    save_list(items)
    return items
