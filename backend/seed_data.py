import database
from datetime import datetime, timedelta

def seed():
    print("Seeding data for verification...")
    
    today = datetime.now().date()
    
    # 1. Prediction Scenario: Item bought 8 days ago (Rule: 6-10 days -> suggest)
    date_old = today - timedelta(days=8)
    database.add_to_history("eggs", str(date_old), str(date_old + timedelta(days=14)))
    print(f"Added 'eggs' bought on {date_old} (should trigger Prediction)")

    # 2. Expiry Scenario: Item expiring tomorrow (Rule: invalid < 0, warn <= 2)python seed_data.py

    date_recent = today - timedelta(days=5)
    expiry_soon = today + timedelta(days=1)
    database.add_to_history("yogurt", str(date_recent), str(expiry_soon))
    print(f"Added 'yogurt' expiring on {expiry_soon} (should trigger Expiry Alert)")

    # 3. Health Scenario is live check (buy soda)
    print("Health scenario: Type 'buy soda' in the chat.")

if __name__ == "__main__":
    seed()
