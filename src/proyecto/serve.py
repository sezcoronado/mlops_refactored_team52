
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Obesity Prediction API")

class Item(BaseModel):
    Age: float | None = None
    Height: float | None = None
    Weight: float | None = None

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(item: Item):
    return {"prediction": "Normal_Weight"}
