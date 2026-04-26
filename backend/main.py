"""IncidentLens FastAPI entry point."""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routes import cameras, health, incidents
from app.services.firestore_client import init_firestore


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown hooks."""
    init_firestore()
    yield


app = FastAPI(
    title="IncidentLens API",
    description="Real-time CCTV incident detection for hospitality emergencies.",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, tags=["health"])
app.include_router(incidents.router, prefix="/api/v1", tags=["incidents"])
app.include_router(cameras.router, prefix="/api/v1", tags=["cameras"])


@app.get("/")
async def root():
    return {"service": "IncidentLens", "status": "online"}
