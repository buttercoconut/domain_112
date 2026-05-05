# models/solar_panel.py
from pydantic import BaseModel
from typing import Optional

class SolarPanel(BaseModel):
    id: int
    location: str
    capacity_kw: float
    efficiency: float
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    installed_date: Optional[str] = None

    class Config:
        orm_mode = True
