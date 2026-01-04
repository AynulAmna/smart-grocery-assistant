from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timedelta
import re
import logic
import database


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserCommand(BaseModel):
    message: str

class ItemAction(BaseModel):
    item: str

class DeleteAction(BaseModel):
    id: int

@app.get("/")
def read_root():
    return {"status": "Smart Grocery Assistant Online"}

@app.get("/api/list")
def get_list():
    return database.load_list()

@app.post("/api/list/add")
def add_item_endpoint(action: ItemAction):
    updated_list = database.add_item_to_list(action.item)
    # Also add to history as if "just bought" or intend to buy? 
    # For now, let's say history is for "purchased" items. 
    # Maybe we only add to history when they say "bought"?
    # For simplicity in this demo, adding to list -> intended to buy.
    return updated_list

@app.post("/api/list/delete")
def delete_item_endpoint(action: DeleteAction):
    return database.remove_item_from_list(action.id)

@app.post("/api/chat")
def chat_endpoint(command: UserCommand):
    user_text = command.message.lower()
    response_text = ""
    structured_action = None
    
    # 1. Buy/Add logic
    match = re.search(r"(buy|add|need) (.+)", user_text)
    if match:
        item = match.group(2).strip()
        
        # Check health
        health_alt = logic.get_healthier_alternative(item)
        if health_alt:
            response_text = f"Added '{item}'. 💡 Suggestion: Consider '{health_alt}' for a healthier choice."
            structured_action = {"type": "health_suggestion", "item": item, "suggestion": health_alt}
        else:
            response_text = f"Added '{item}' to your list."
        
        # Add to actual list
        database.add_item_to_list(item)
        
        # Add to history (simulating purchase for rules)
        today = datetime.now().date()
        expiry = today + timedelta(days=7)
        database.add_to_history(item, str(today), str(expiry))
        
    elif "remind" in user_text or "expiry" in user_text:
        alerts = logic.check_expiring_soon()
        if alerts:
            response_text = "Checking expiry dates... (Seen in panel)"
            structured_action = {"type": "show_expiry", "data": alerts}
        else:
            response_text = "No items are expiring soon."
            
    elif "predict" in user_text or "missing" in user_text:
        suggestions = logic.predict_missing_items()
        if suggestions:
            response_text = "Checking history... (Seen in panel)"
            structured_action = {"type": "show_predictions", "data": suggestions}
        else:
            response_text = "No purchase history predictions available yet."
            
    else:
        response_text = "I didn't understand. Try 'buy [item]', 'check expiry', or 'predict missing'."

    return {
        "reply": response_text,
        "action": structured_action
    }

@app.get("/api/reminders")
def get_reminders():
    return {
        "expiry": logic.check_expiring_soon(),
        "predictions": logic.predict_missing_items()
    }
