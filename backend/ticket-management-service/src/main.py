from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def read_root():
    return {"message": "Ticket Management Service is running!"}

@app.get("/tickets")
async def get_tickets():
    return [{"id": 1, "subject": "Test Ticket", "status": "Open"}]

