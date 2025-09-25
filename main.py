# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from agent1 import get_forex_prediction

app = FastAPI()

class ForexRequest(BaseModel):
    days: int

@app.post("/forecast")
def forecast(req: ForexRequest):
    prompt = f"Predict the USD/INR forex price after {req.days} days"
    result = get_forex_prediction(prompt)
    return {"days": req.days, "forecast": result}
