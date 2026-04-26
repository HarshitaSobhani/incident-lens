#!/bin/bash
# Quick local smoke test for the backend.
# Requires .env configured with GEMINI_API_KEY and firebase-adminsdk.json present.
set -euo pipefail

cd "$(dirname "$0")/../backend"

if [ ! -d .venv ]; then
  echo "Creating venv..."
  python3.12 -m venv .venv
fi

source .venv/bin/activate
pip install -q -r requirements.txt

echo "Starting uvicorn on :8080..."
uvicorn main:app --reload --port 8080 &
SERVER_PID=$!

cleanup() { kill "$SERVER_PID" 2>/dev/null || true; }
trap cleanup EXIT

sleep 3

echo ""
echo "=== Health ==="
curl -s http://localhost:8080/health | python -m json.tool

echo ""
echo "=== Ready. Ctrl+C to stop. ==="
wait "$SERVER_PID"
