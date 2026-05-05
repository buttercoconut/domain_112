# api/control.py
from fastapi import APIRouter

router = APIRouter(prefix="/control", tags=["control"])

@router.post("/shutdown")
async def shutdown_system():
    # Placeholder for actual shutdown logic
    return {"status": "shutting down"}
