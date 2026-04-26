# IncidentLens Flutter Dashboard

Flutter Web dashboard for the control room.

## Generate scaffold

```bash
cd frontend
flutter create . --platforms=web --org com.incidentlens --project-name incident_lens
flutter pub add firebase_core firebase_auth cloud_firestore firebase_messaging http provider go_router
```

## Run locally

```bash
flutter run -d chrome --web-port=3000
```

## Planned screens

- `/` Dashboard — 6-camera grid, realtime alert sidebar
- `/incident/:id` Incident detail — Gemini brief, ack/resolve actions
- `/cameras` Camera manager — add/remove feeds
- `/login` Firebase Auth email link

## Env

`lib/firebase_options.dart` — generated via `flutterfire configure`.
