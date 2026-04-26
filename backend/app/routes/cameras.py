"""Camera management endpoints."""
from fastapi import APIRouter

from app.services import firestore_client

router = APIRouter()


@router.get("/cameras")
async def list_cameras():
    return await firestore_client.list_cameras()
