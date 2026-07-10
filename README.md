# incident-lens
IncidentLens watches every camera feed with Gemini Vision. Detects falls, fights, fire, smoke, unconscious persons. Dispatches alerts to staff in under 5 seconds. Generates responder briefs in plain language. Protects guest privacy via automatic face blurring.
# IncidentLens

**Real-time CCTV incident detection for hospitality emergencies.** Submitted to Google Solution Challenge 2026 — Track 2: Rapid Crisis Response.

## Problem

Hotels face sudden emergencies — guest falls, fires, altercations, medical events — where every second matters. CCTV footage sits unwatched. Information fragments across front desk, security, and responders. Critical minutes are lost.

## Solution

IncidentLens watches every camera feed with Gemini Vision. Detects falls, fights, fire, smoke, unconscious persons. Dispatches alerts to staff in under 5 seconds. Generates responder briefs in plain language. Protects guest privacy via automatic face blurring.

## Architecture

```
CCTV feed  →  Frame sampler (every 3s)  →  FastAPI  →  Gemini 2.0 Flash Vision
                                                       ↓
                                                  Incident JSON
                                                       ↓
                                              Firestore (realtime)
                                                       ↓
                                   Flutter dashboard  +  FCM push  +  Email
```

## Tech stack

| Layer | Tech |
|---|---|
| AI | Gemini 2.0 Flash (vision) |
| Backend | FastAPI on Cloud Run |
| DB | Firestore |
| Alerts | Firebase Cloud Messaging |
| Frontend | Flutter Web |
| Hosting | Firebase Hosting |
| Auth | Firebase Auth |

## Repo layout

```
backend/       FastAPI service + Gemini client
frontend/      Flutter web dashboard
firebase/      Firestore rules + indexes
sample_data/   Demo CCTV clips
docs/          Architecture, demo script, deck outline
scripts/       Deploy + seeding helpers
```

## Quickstart

```bash
# Backend
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add GEMINI_API_KEY + Firebase creds
uvicorn main:app --reload

# Frontend
cd frontend
flutter pub get
flutter run -d chrome
```

## Limitations

This is a hackathon submission (Google Solution Challenge 2026), not a production safety system — treat it as a proof of concept, not something to actually deploy in a hotel:

- **No measured false-negative rate.** There's no benchmark dataset of real falls/fires/altercations this has been evaluated against — "detects falls, fights, fire, smoke" describes what the prompt asks Gemini Vision to look for, not a validated detection rate. A missed real emergency is the failure mode that matters most here, and it's currently unmeasured.
- **3-second frame sampling is a latency/cost tradeoff, not a guarantee.** A fast-moving incident (a fall, an ignition) can happen and partially resolve between sampled frames.
- **Face-blurring is OpenCV-based, not adversarially tested.** It's a privacy best-effort, not a guarantee against re-identification, especially in low light or partial occlusion.
- **Single-vendor dependency.** Detection quality is entirely gated on Gemini 2.0 Flash Vision's behavior on CCTV-style footage — no fallback model or on-prem alternative, and no vendor SLA for a safety-relevant workload.
- **Alert dispatch has no confirmed-receipt loop.** FCM push is fire-and-forget from the backend's perspective; there's no acknowledgment tracking to confirm a human actually saw the alert.
- **Untested at real CCTV scale.** Built and demoed against sample clips (`sample_data/`), not continuous multi-camera production feeds, so behavior under sustained load / camera dropout is unknown.

## SDG alignment

- **SDG 3** Good Health and Well-being
- **SDG 11** Sustainable Cities and Communities
- **SDG 16** Peace, Justice and Strong Institutions

## Team

Harshita — solo build. GLS University, Ahmedabad.

## License

MIT
