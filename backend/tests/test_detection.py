"""Smoke test for detection pipeline (requires GEMINI_API_KEY)."""
import asyncio
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.services.gemini_client import detect_incident  # noqa: E402


@pytest.mark.asyncio
@pytest.mark.integration
async def test_detects_no_incident_on_empty_scene():
    """A plain lobby photo should not trigger an alert."""
    sample = Path(__file__).parent / "fixtures" / "empty_lobby.jpg"
    if not sample.exists():
        pytest.skip("Fixture not available. Add empty_lobby.jpg to fixtures/.")

    result = await detect_incident(sample.read_bytes())
    assert result.incident_detected is False or result.confidence < 0.55


if __name__ == "__main__":
    asyncio.run(test_detects_no_incident_on_empty_scene())
