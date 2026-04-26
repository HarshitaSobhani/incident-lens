"""Camera domain model."""
from datetime import datetime

from pydantic import BaseModel, Field


class Camera(BaseModel):
    id: str | None = None
    label: str
    location: str
    floor: str | None = None
    zone: str | None = None
    stream_url: str | None = None
    is_active: bool = True
    last_frame_at: datetime | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
