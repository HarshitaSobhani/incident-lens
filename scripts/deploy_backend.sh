#!/bin/bash
# Deploy backend to Cloud Run. Requires gcloud CLI + auth.
set -euo pipefail

PROJECT_ID=${FIREBASE_PROJECT_ID:-incident-lens}
REGION=${REGION:-asia-south1}
SERVICE=incident-lens-api

cd "$(dirname "$0")/../backend"

echo "Building image..."
gcloud builds submit --tag "gcr.io/${PROJECT_ID}/${SERVICE}"

echo "Deploying to Cloud Run..."
gcloud run deploy "${SERVICE}" \
  --image "gcr.io/${PROJECT_ID}/${SERVICE}" \
  --region "${REGION}" \
  --platform managed \
  --allow-unauthenticated \
  --memory 1Gi \
  --cpu 1 \
  --timeout 60 \
  --concurrency 10 \
  --set-env-vars "GEMINI_MODEL=gemini-2.0-flash,FIREBASE_PROJECT_ID=${PROJECT_ID}"

echo "Done. URL:"
gcloud run services describe "${SERVICE}" --region "${REGION}" --format='value(status.url)'
