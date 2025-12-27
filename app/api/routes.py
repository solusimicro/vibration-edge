# Endpoint SCADA data service
# This service handles the endpoints for SCADA data retrieval and processing.
"""app/api/routes.py"""

from fastapi import APIRouter
from app.models.schema import VibRequest
from app.services.feature_engine import process_vibration

router = APIRouter()

@router.post("/vibration/process")
def process(req: VibRequest):
    return process_vibration(req)
