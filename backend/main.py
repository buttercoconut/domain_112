# main.py
from fastapi import FastAPI
from app.api import monitoring, control, analytics

app = FastAPI(title="Solar Power System API")

app.include_router(monitoring.router)
app.include_router(control.router)
app.include_router(analytics.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Solar Power System API"}
