
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

# Carrega o modelo UMA vez, quando o servidor liga
modelo = joblib.load("modelo_diamantes.joblib")

app = FastAPI(title="API de Diamantes")

class Diamante(BaseModel):
    carat: float = Field(..., gt=0)
    cut: str
    color: str
    clarity: str
    depth: float
    table: float
    x: float
    y: float
    z: float

@app.get("/")
def status():
    return {"status": "online"}

@app.post("/prever")
def prever(d: Diamante):
    entrada = pd.DataFrame([d.model_dump()])
    preco = float(modelo.predict(entrada)[0])
    return {"preco_previsto_usd": round(preco, 2)}
