
from fastapi import APIRouter

router = APIRouter()


@router.get("/", tags=["System"])
def home():
    return {
        "message": "Welcome to CloudOps Autopilot",
        "status": "running",
        "version": "0.1.0"
    }

