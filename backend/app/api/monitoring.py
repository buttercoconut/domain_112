# api/monitoring.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List

from ..models.solar_panel import SolarPanel
from ..schemas.monitoring_schema import MonitoringData
from ..config import settings

router = APIRouter(prefix="/monitoring", tags=["monitoring"])

# Dummy in-memory store for demo purposes
monitoring_db: List[MonitoringData] = []

@router.get("/latest", response_model=List[MonitoringData])
async def get_latest_data(limit: int = 10):
    return monitoring_db[-limit:]

@router.post("/record", response_model=MonitoringData)
async def record_data(data: MonitoringData):
    monitoring_db.append(data)
    return data
