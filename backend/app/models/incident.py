"""Incident domain models."""
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class IncidentType(str, Enum):
    FALL = "fall"
    FIGHT = "fight"
    FIRE = "fire"
    SMOKE = "smoke"
    UNCONSCIOUS = "unconscious"
    MEDICAL = "medical_distress"
    INTRUSION = "intrusion"
    NONE = "none"


class Severity(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class IncidentStatus(str, Enum):
    NEW = "new"
    ACKNOWLEDGED = "acknowledged"
    DISPATCHED = "dispatched"
    RESOLVED = "resolved"
    FALSE_POSITIVE = "false_positive"


class DetectionResult(BaseModel):
    """Raw output from Gemini vision call."""

    incident_detected: bool
    incident_type: IncidentType
    severity: Severity
    confidence: float = Field(ge=0.0, le=1.0)
    description: str
    recommended_action: str
    people_count: int = 0


class Incident(BaseModel):
    """Persisted incident record."""

    id: str | None = None
    camera_id: str
    camera_label: str
    incident_type: IncidentType
    severity: Severity
    confidence: float
    description: str
    recommended_action: str
    status: IncidentStatus = IncidentStatus.NEW
    frame_url: str | None = None
    responder_brief: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    acknowledged_by: str | None = None
    acknowledged_at: datetime | None = None
