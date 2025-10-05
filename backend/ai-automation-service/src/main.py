from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Ticket(BaseModel):
    subject: str
    description: str

@app.get("/")
async def read_root():
    return {"message": "AI Automation Service is running!"}

@app.post("/classify_ticket")
async def classify_ticket(ticket: Ticket):
    # Placeholder for AI classification logic
    # In a real scenario, this would use an LLM or a trained model
    if "urgent" in ticket.subject.lower() or "critical" in ticket.description.lower():
        category = "Urgent Support"
        priority = "High"
    elif "billing" in ticket.subject.lower() or "invoice" in ticket.description.lower():
        category = "Billing Inquiry"
        priority = "Medium"
    else:
        category = "General Support"
        priority = "Low"
    return {"category": category, "priority": priority}

@app.post("/suggest_response")
async def suggest_response(ticket: Ticket):
    # Placeholder for AI response generation logic
    # In a real scenario, this would use an LLM to generate a response
    suggested_text = f"Thank you for contacting support regarding '{ticket.subject}'. We are looking into your issue. Based on your description, it seems to be related to {ticket.description}. Please provide any additional details if possible."
    return {"suggested_response": suggested_text}

