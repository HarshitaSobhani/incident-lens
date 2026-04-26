"""Incident detection and alert endpoints."""
import logging
from typing import Annotated

from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.config import settings
from app.models.incident import (
    DetectionResult,
    Incident,
    IncidentStatus,
    IncidentType,
)
from app.services import alert_dispatcher, firestore_client, gemini_client
from app.services.frame_sampler import bytes_to_frame, frame_to_jpeg
from app.utils.face_blur import blur_faces

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/incidents/detect", response_model=DetectionResult)
async def detect_from_frame(
    frame: Annotated[UploadFile, File(description="Single CCTV frame as JPEG/PNG")],
    camera_id: Annotated[str, Form()],
    camera_label: Annotated[str, Form()],
    location: Annotated[str, Form()] = "unknown",
):
    """Run detection on a single frame. Persist + dispatch if incident found."""
    image_bytes = await frame.read()

    if settings.enable_face_blur:
        img = bytes_to_frame(image_bytes)
        img = blur_faces(img)
        image_bytes = frame_to_jpeg(img)

    try:
        result = await gemini_client.detect_incident(image_bytes)
    except RuntimeError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    should_alert = (
        result.incident_detected
        and result.incident_type != IncidentType.NONE
        and result.confidence >= settings.min_incident_confidence
    )

    if should_alert:
        incident = Incident(
            camera_id=camera_id,
            camera_label=camera_label,
            incident_type=result.incident_type,
            severity=result.severity,
            confidence=result.confidence,
            description=result.description,
            recommended_action=result.recommended_action,
            status=IncidentStatus.NEW,
        )

        try:
            brief = await gemini_client.generate_responder_brief(
                incident_type=result.incident_type.value,
                severity=result.severity.value,
                location=location,
                camera_label=camera_label,
                description=result.description,
            )
            incident.responder_brief = brief

            incident_id = await firestore_client.save_incident(incident)
            incident.id = incident_id

            await alert_dispatcher.dispatch_alert(incident, brief)
            await alert_dispatcher.send_email_brief(incident, brief)
        except Exception as exc:
            logger.exception("Alert pipeline failed for %s: %s", camera_id, exc)

    return result


@router.get("/incidents")
async def list_incidents(limit: int = 50):
    return await firestore_client.list_recent_incidents(limit=limit)


@router.patch("/incidents/{incident_id}/acknowledge")
async def acknowledge_incident(incident_id: str, actor: str = "staff"):
    await firestore_client.update_incident_status(
        incident_id, IncidentStatus.ACKNOWLEDGED, actor=actor
    )
    return {"status": "acknowledged", "incident_id": incident_id}


@router.patch("/incidents/{incident_id}/resolve")
async def resolve_incident(incident_id: str):
    await firestore_client.update_incident_status(incident_id, IncidentStatus.RESOLVED)
    return {"status": "resolved", "incident_id": incident_id}
