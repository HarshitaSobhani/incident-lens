"""Gemini vision + text client for incident detection."""
import json
import logging
from datetime import datetime

import google.generativeai as genai

from app.config import settings
from app.models.incident import DetectionResult
from app.utils.prompt_templates import (
    INCIDENT_DETECTION_PROMPT,
    RESPONDER_BRIEF_PROMPT,
)

logger = logging.getLogger(__name__)

_configured = False


def _configure() -> None:
    global _configured
    if not _configured:
        if not settings.gemini_api_key:
            raise RuntimeError("GEMINI_API_KEY not set")
        genai.configure(api_key=settings.gemini_api_key)
        _configured = True


def _get_model() -> genai.GenerativeModel:
    _configure()
    return genai.GenerativeModel(settings.gemini_model)


async def detect_incident(image_bytes: bytes, mime_type: str = "image/jpeg") -> DetectionResult:
    """Send a frame to Gemini and parse structured detection output."""
    model = _get_model()

    response = await model.generate_content_async(
        [
            INCIDENT_DETECTION_PROMPT,
            {"mime_type": mime_type, "data": image_bytes},
        ],
        generation_config={
            "response_mime_type": "application/json",
            "temperature": 0.2,
        },
    )

    try:
        payload = json.loads(response.text)
        return DetectionResult(**payload)
    except (json.JSONDecodeError, ValueError) as exc:
        logger.error("Gemini returned malformed JSON: %s", response.text)
        raise RuntimeError(f"Detection parse error: {exc}") from exc


async def generate_responder_brief(
    incident_type: str,
    severity: str,
    location: str,
    camera_label: str,
    description: str,
) -> str:
    """Short brief for responders arriving on scene."""
    model = _get_model()

    prompt = RESPONDER_BRIEF_PROMPT.format(
        incident_type=incident_type,
        severity=severity,
        location=location,
        camera_label=camera_label,
        timestamp=datetime.utcnow().isoformat(timespec="seconds"),
        description=description,
    )

    response = await model.generate_content_async(
        prompt, generation_config={"temperature": 0.3}
    )
    return response.text.strip()
