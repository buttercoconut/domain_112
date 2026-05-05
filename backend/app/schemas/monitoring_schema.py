# schemas/monitoring_schema.py
from pydantic import BaseModel
from datetime import datetime

class MonitoringData(BaseModel):
    timestamp: datetime
    solar_panel_id: int
    inverter_id: int
    grid_connection_id: int
    power_output_kw: float
    voltage: float
    current: float
    temperature: float

    class Config:
        orm_mode = True
