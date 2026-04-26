"""Dispatch alerts to staff and responders via FCM + email."""
import logging

from firebase_admin import messaging

from app.models.incident import Incident, Severity

logger = logging.getLogger(__name__)


SEVERITY_CHANNEL = {
    Severity.CRITICAL: "critical_alerts",
    Severity.HIGH: "high_alerts",
    Severity.MEDIUM: "general_alerts",
    Severity.LOW: "general_alerts",
}


async def dispatch_alert(incident: Incident, responder_brief: str) -> bool:
    """Send push notification to all subscribed staff devices.

    Returns True on success, False on failure (does not raise).
    """
    try:
        channel = SEVERITY_CHANNEL[incident.severity]
        title = f"[{incident.severity.value.upper()}] {incident.incident_type.value} at {incident.camera_label}"
        body = responder_brief.split("\n")[0][:120]

        msg = messaging.Message(
            notification=messaging.Notification(title=title, body=body),
            data={
                "incident_id": incident.id or "",
                "camera_id": incident.camera_id,
                "severity": incident.severity.value,
                "type": incident.incident_type.value,
            },
            topic=channel,
            android=messaging.AndroidConfig(priority="high"),
        )
        messaging.send(msg)
        logger.info("Alert dispatched for incident %s to topic %s", incident.id, channel)
        return True
    except Exception as exc:
        logger.error("Alert dispatch failed: %s", exc)
        return False


async def send_email_brief(incident: Incident, responder_brief: str) -> bool:
    """Stub for SendGrid or SMTP. Logs in demo mode."""
    logger.info(
        "EMAIL (stub) | to=responders | subject=[%s] %s | body=%s",
        incident.severity.value,
        incident.incident_type.value,
        responder_brief,
    )
    return True
