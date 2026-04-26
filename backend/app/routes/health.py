"""Health check endpoint."""
from fastapi import APIRouter

from app.config import settings

router = APIRouter()


@router.get("/health")
async def health():
    return {
        "status": "ok",
        "model": settings.gemini_model,
        "face_blur": settings.enable_face_blur,
    }
