# Local Setup — Step by Step

Follow this in order. Estimated time: 60–90 minutes.

## 1. Clone & environment

```bash
git clone <your-fork-url> incident-lens
cd incident-lens
git init   # if fresh
git add -A && git commit -m "chore: initial scaffold"
```

## 2. Firebase project

1. Go to https://console.firebase.google.com → **Add project** → name it `incident-lens`.
2. Enable **Firestore Database** (production mode, region `asia-south1`).
3. Enable **Authentication** → Email/Password.
4. Enable **Cloud Messaging**.
5. Project Settings → **Service accounts** → **Generate new private key**. Save as `backend/firebase-adminsdk.json`. Gitignored.
6. Install CLI: `npm install -g firebase-tools` → `firebase login`.
7. Deploy rules + indexes:
   ```bash
   cd firebase
   firebase use incident-lens
   firebase deploy --only firestore:rules,firestore:indexes
   cd ..
   ```

## 3. Gemini API key

1. Go to https://aistudio.google.com/apikey → **Create API key** in `incident-lens` project.
2. Copy `.env.example` to `.env`, paste key into `GEMINI_API_KEY`.

## 4. Backend

```bash
cd backend
python3.12 -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp ../.env.example .env          # edit with your values
uvicorn main:app --reload --port 8080
```

Smoke test:
```bash
curl http://localhost:8080/health
# {"status":"ok","model":"gemini-2.0-flash","face_blur":true}
```

Seed demo cameras:
```bash
python ../scripts/seed_firestore.py
```

Test detection with a sample frame:
```bash
curl -X POST http://localhost:8080/api/v1/incidents/detect \
  -F "frame=@../sample_data/clips/test_fall.jpg" \
  -F "camera_id=cam_002" \
  -F "camera_label=Corridor 3F West" \
  -F "location=3rd Floor"
```

## 5. Frontend

```bash
cd frontend
flutter --version   # ensure 3.22+
flutter create . --platforms=web --org com.incidentlens --project-name incident_lens
flutter pub get

# FlutterFire config
dart pub global activate flutterfire_cli
flutterfire configure --project=incident-lens --platforms=web
# This overwrites lib/firebase_options.dart with real values.

flutter run -d chrome --web-port=3000
```

Create a test user in Firebase Auth console → sign in via the app at `http://localhost:3000/login`.

## 6. End-to-end test

1. Dashboard shows 6 empty camera tiles.
2. Run the detect curl with a fall frame.
3. Within 1 second, the alert sidebar shows a new incident, the Corridor tile flashes red.
4. Click the alert → detail screen → see Gemini responder brief.
5. Acknowledge → Resolve. Tile clears.

## 7. Deploy

### Backend (Cloud Run)

```bash
# Enable APIs first (one-time)
gcloud services enable run.googleapis.com cloudbuild.googleapis.com \
  artifactregistry.googleapis.com secretmanager.googleapis.com \
  --project=incident-lens

# Put GEMINI_API_KEY in Secret Manager
echo -n "$GEMINI_API_KEY" | gcloud secrets create gemini-key --data-file=- --project=incident-lens

./scripts/deploy_backend.sh
```

Grant Cloud Run service account access to the secret and to Firestore.

### Frontend (Firebase Hosting)

```bash
cd frontend
flutter build web --release
cd ../firebase
firebase deploy --only hosting
```

## 8. Common gotchas

- **Firestore permission denied:** your ADC or service account lacks `roles/datastore.user`. Grant on IAM.
- **Gemini 429:** free tier rate-limited. Upgrade billing on AI Studio or slow sample interval.
- **OpenCV on Cloud Run:** must use `opencv-python-headless`, not `opencv-python` (already in requirements).
- **Flutter web CORS:** add your Cloud Run URL to `cors_origins` in `backend/app/config.py`.
- **FCM topics:** subscribe each staff device to `critical_alerts` / `high_alerts` / `general_alerts` in the Flutter app on first launch.
