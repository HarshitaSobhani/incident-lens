"""Seed Firestore with demo cameras for the submission video."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))

import firebase_admin
from firebase_admin import credentials, firestore

CRED_PATH = os.getenv("FIREBASE_CREDENTIALS_PATH", "./firebase-adminsdk.json")
PROJECT_ID = os.getenv("FIREBASE_PROJECT_ID", "incident-lens")


DEMO_CAMERAS = [
    {"label": "Lobby - Main Entrance", "location": "Ground Floor", "zone": "Lobby"},
    {"label": "Corridor 3F West", "location": "3rd Floor", "zone": "Guest Rooms"},
    {"label": "Pool Deck", "location": "Rooftop", "zone": "Recreation"},
    {"label": "Kitchen Prep Area", "location": "Ground Floor", "zone": "Back of House"},
    {"label": "Parking B2", "location": "Basement 2", "zone": "Parking"},
    {"label": "Gym Floor", "location": "2nd Floor", "zone": "Recreation"},
]


def main() -> None:
    cred = credentials.Certificate(CRED_PATH)
    firebase_admin.initialize_app(cred, {"projectId": PROJECT_ID})
    db = firestore.client()

    batch = db.batch()
    for idx, cam in enumerate(DEMO_CAMERAS, start=1):
        ref = db.collection("cameras").document(f"cam_{idx:03d}")
        batch.set(ref, {**cam, "is_active": True})
    batch.commit()

    print(f"Seeded {len(DEMO_CAMERAS)} cameras.")


if __name__ == "__main__":
    main()
