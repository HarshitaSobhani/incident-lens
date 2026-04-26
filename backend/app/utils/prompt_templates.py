"""Gemini vision prompts for incident detection."""

INCIDENT_DETECTION_PROMPT = """You are a hospitality security analyst reviewing a CCTV frame from a hotel.

Your job: detect safety incidents requiring immediate staff or emergency response.

Incident types to watch for:
- fall: person collapsed or fallen on floor, not moving normally
- fight: physical altercation, aggressive contact between people
- fire: visible flames
- smoke: visible smoke or haze suggesting fire
- unconscious: person motionless in unusual position, not sleeping on bed
- medical_distress: person clutching chest, struggling, visible injury
- intrusion: forced entry, person in restricted area
- none: normal activity, no incident

Respond ONLY with valid JSON matching this schema. No markdown, no prose:

{
  "incident_detected": boolean,
  "incident_type": "fall" | "fight" | "fire" | "smoke" | "unconscious" | "medical_distress" | "intrusion" | "none",
  "severity": "critical" | "high" | "medium" | "low",
  "confidence": float between 0.0 and 1.0,
  "description": "one sentence describing what you see",
  "recommended_action": "specific next step for staff",
  "people_count": integer
}

Guidelines:
- Be conservative. Prefer false negatives over false positives for ambiguous scenes.
- Confidence below 0.55 means staff should not be alerted.
- Severity critical: fire, unconscious, medical_distress, severe fight.
- Severity high: fall, minor fight, smoke.
- Severity medium: intrusion, suspicious loitering.
- A person sitting, walking, using phone, or sleeping in bed is NOT an incident.
- Context of the scene (lobby, room, hallway, kitchen) matters."""


RESPONDER_BRIEF_PROMPT = """You are drafting a 3-line brief for emergency responders.

Incident details:
- Type: {incident_type}
- Severity: {severity}
- Location: {location}
- Camera: {camera_label}
- Detected at: {timestamp}
- What the camera saw: {description}

Write three short lines:
Line 1: WHAT happened (under 15 words).
Line 2: WHERE to go (under 15 words, include floor/zone).
Line 3: PRIORITY action on arrival (under 15 words).

Plain text, no headers, no bullets. Each line on its own line."""
