# IncidentLens Architecture

## High-level flow

```
 ┌────────────┐     ┌──────────────┐     ┌──────────────────┐     ┌──────────────┐
 │ CCTV feed  │────▶│ Frame sampler │────▶│ Face blur (OpenCV)│────▶│ Gemini Vision│
 └────────────┘     └──────────────┘     └──────────────────┘     └──────┬───────┘
                                                                         │ JSON
                                                                         ▼
                                                                  ┌─────────────┐
                                                                  │  Confidence │
                                                                  │   gate ≥ τ  │
                                                                  └──────┬──────┘
                                                                         │
                                                 ┌───────────────────────┼────────────────────────┐
                                                 ▼                       ▼                        ▼
                                         ┌──────────────┐        ┌──────────────┐        ┌────────────────┐
                                         │  Firestore   │        │ Gemini brief │        │  FCM push      │
                                         │  incidents   │        │  (3 lines)   │        │  + Email stub  │
                                         └──────┬───────┘        └──────┬───────┘        └────────────────┘
                                                │                       │
                                                └───────────┬───────────┘
                                                            ▼
                                                   ┌─────────────────┐
                                                   │ Flutter dashboard│
                                                   │ (realtime feed)  │
                                                   └─────────────────┘
```

## Components

### Frame sampler
`OpenCV VideoCapture` samples one frame every `FRAME_SAMPLE_INTERVAL_SEC` (default 3s) from each camera feed. For demo, pre-recorded hotel CCTV clips drive the pipeline.

### Face blur
Haar cascade detects faces on-device. Faces are Gaussian blurred before any network call. No raw guest face ever leaves the edge. `RETAIN_FRAMES_HOURS=0` means frames are discarded after detection.

### Gemini Vision
`gemini-2.0-flash` with structured JSON output (`response_mime_type: application/json`). Deterministic temperature (0.2). Prompt enumerates 8 incident types + severity rubric + conservative bias toward false negatives.

### Confidence gate
Detections below `MIN_INCIDENT_CONFIDENCE` (default 0.55) are logged but suppressed from alerts. Cuts noise.

### Firestore
`incidents` collection holds the alert record. Realtime listeners on the dashboard stream new incidents in under 1 second. Admin SDK writes server-side only; rules block client writes.

### Responder brief
Second Gemini call produces a 3-line brief — WHAT, WHERE, PRIORITY — formatted for responder glance.

### Alert fan-out
`firebase-admin messaging.send` posts to topic channels keyed by severity (`critical_alerts`, `high_alerts`, `general_alerts`). Staff devices subscribe by role. Email stub ready to swap with SendGrid.

## Latency budget

| Stage | Target |
|---|---|
| Frame capture | <50 ms |
| Face blur | <100 ms |
| Gemini call | <2000 ms |
| Firestore write | <300 ms |
| FCM dispatch | <500 ms |
| Total detect→alert | **<5 seconds** |

## Privacy & security

- Face blur on by default.
- No persisted raw frames (`RETAIN_FRAMES_HOURS=0`).
- Firestore rules restrict reads to authenticated staff with role claim.
- Acknowledgement audit trail per incident.
- API keys stored in Cloud Run secrets, never in repo.

## Scale path

- Cloud Run autoscales per camera request volume.
- Batch multiple cameras into a single Gemini call where scenes share context.
- Firestore sharding by `camera_id` prefix at 100+ cameras.
- For 1000+ cameras, move hot path to Vertex AI endpoint with pinned Gemini model.
