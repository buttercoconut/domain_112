# api/analytics.py
from fastapi import APIRouter
import numpy as np
import statsmodels.api as sm
from datetime import datetime
from typing import List

router = APIRouter(prefix="/analytics", tags=["analytics"])

# Dummy data store
power_history: List[float] = []

@router.post("/record")
async def record_power(value: float):
    power_history.append(value)
    return {"status": "recorded"}

@router.get("/predict", response_model=float)
async def predict_next():
    if len(power_history) < 3:
        return 0.0
    model = sm.tsa.ARIMA(power_history, order=(1,0,0)).fit()
    forecast = model.forecast(steps=1)
    return float(forecast[0])
