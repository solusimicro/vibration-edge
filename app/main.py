# Entry FastAPI application
"""app/main.py"""

from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="Vibration Feature Engine")

@app.get("/")
def root():
    return {
        "status": "running",
        "service": "vibration-feature-engine"
    }

app.include_router(router)
