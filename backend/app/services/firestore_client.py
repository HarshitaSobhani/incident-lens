"""Firestore client for persisting incidents and cameras."""
import logging
import os
from datetime import datetime
from typing import Any

import firebase_admin
from firebase_admin import credentials, firestore

from app.config import settings
from app.models.incident import Incident, IncidentStatus

logger = logging.getLogger(__name__)

_db = None


def init_firestore() -> None:
    """Initialize Firebase Admin SDK if credentials available."""
    global _db
    if firebase_admin._apps:
        _db = firestore.client()
        return

    cred_path = settings.firebase_credentials_path
    if not os.path.exists(cred_path):
        logger.warning(
            "Firebase credentials not found at %s. Running in offline mode.", cred_path
        )
        return

    cred = credentials.Certificate(cred_path)
    firebase_admin.initialize_app(cred, {"projectId": settings.firebase_project_id})
    _db = firestore.client()
    logger.info("Firestore initialized for project %s", settings.firebase_project_id)


def _require_db():
    if _db is None:
        raise RuntimeError("Firestore not initialized. Check firebase credentials.")
    return _db


async def save_incident(incident: Incident) -> str:
    """Persist a new incident. Returns doc id."""
    db = _require_db()
    doc_ref = db.collection("incidents").document()
    payload = incident.model_dump(exclude={"id"})
    payload["created_at"] = firestore.SERVER_TIMESTAMP
    doc_ref.set(payload)
    return doc_ref.id


async def list_recent_incidents(limit: int = 50) -> list[dict[str, Any]]:
    db = _require_db()
    query = (
        db.collection("incidents")
        .order_by("created_at", direction=firestore.Query.DESCENDING)
        .limit(limit)
    )
    return [{"id": doc.id, **doc.to_dict()} for doc in query.stream()]


async def update_incident_status(
    incident_id: str, status: IncidentStatus, actor: str | None = None
) -> None:
    db = _require_db()
    update: dict[str, Any] = {"status": status.value}
    if status == IncidentStatus.ACKNOWLEDGED and actor:
        update["acknowledged_by"] = actor
        update["acknowledged_at"] = datetime.utcnow()
    db.collection("incidents").document(incident_id).update(update)


async def list_cameras() -> list[dict[str, Any]]:
    db = _require_db()
    return [{"id": doc.id, **doc.to_dict()} for doc in db.collection("cameras").stream()]
