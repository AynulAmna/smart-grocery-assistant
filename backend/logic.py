from datetime import datetime, timedelta
from typing import List, Dict, Optional
import database

def get_healthier_alternative(item_name: str) -> Optional[str]:
    """
    Checks if there is a healthier alternative for the given item.
    """
    products = database.load_products()
    item_lower = item_name.lower().strip()
    
    # Direct match
    if item_lower in products:
        return products[item_lower].get("healthier_alt")
    
    # Partial match (e.g. "buy white bread" -> matches "white bread")
    for prod, info in products.items():
        if prod in item_lower:
            return info.get("healthier_alt")
            
    return None

def check_expiring_soon(days_threshold: int = 2) -> List[str]:
    """
    Returns a list of messages about items that are expiring soon or already expired.
    """
    history = database.load_history()
    today = datetime.now().date()
    alerts = []

    for entry in history:
        try:
            expiry = datetime.strptime(entry["expiry"], "%Y-%m-%d").date()
            item = entry["item"]
            
            delta = (expiry - today).days
            
            if delta < 0:
                alerts.append(f"⚠️ {item} expired on {entry['expiry']}!")
            elif delta <= days_threshold:
                alerts.append(f"⏰ {item} is expiring soon (in {delta} days).")
                
        except ValueError:
            continue # Skip invalid dates
            
    return alerts

def predict_missing_items() -> List[str]:
    """
    Suggests items to buy based on history (e.g., if bought > 7 days ago).
    For simplicity, we assume items have a 7-day usage cycle.
    """
    history = database.load_history()
    if not history:
        return []

    suggestions = []
    today = datetime.now().date()
    
    # metrics: { item: last_purchase_date }
    last_purchased = {}
    
    for entry in history:
        try:
            p_date = datetime.strptime(entry["date"], "%Y-%m-%d").date()
            item = entry["item"]
            
            # Keep the latest date for each item
            if item not in last_purchased or p_date > last_purchased[item]:
                last_purchased[item] = p_date
        except ValueError:
            continue
            
    for item, last_date in last_purchased.items():
        days_since = (today - last_date).days
        # Rule: If bought between 6 and 10 days ago, suggest it
        if 6 <= days_since <= 10:
             suggestions.append(f"You bought {item} {days_since} days ago. Should I add it to the list?")
             
    return suggestions
