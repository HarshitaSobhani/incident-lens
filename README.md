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

## SDG alignment

- **SDG 3** Good Health and Well-being
- **SDG 11** Sustainable Cities and Communities
- **SDG 16** Peace, Justice and Strong Institutions

## Team

Harshita — solo build. GLS University, Ahmedabad.

## License

MIT
