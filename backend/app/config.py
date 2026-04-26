"""Settings loaded from environment variables."""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.0-flash"

    firebase_project_id: str = "incident-lens"
    firebase_credentials_path: str = "./firebase-adminsdk.json"

    frame_sample_interval_sec: int = 3
    min_incident_confidence: float = 0.55

    alert_email_from: str = "alerts@incidentlens.app"
    alert_email_sendgrid_key: str = ""

    enable_face_blur: bool = True
    retain_frames_hours: int = 0

    cors_origins: list[str] = [
        "http://localhost:3000",
        "http://localhost:8080",
        "https://incident-lens.web.app",
    ]


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
