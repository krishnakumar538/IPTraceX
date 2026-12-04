import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "change-this-development-secret"
    )

    DATABASE = BASE_DIR / "instance" / "iptracex.db"

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    SESSION_COOKIE_SECURE = (
        os.getenv("COOKIE_SECURE", "false").lower() == "true"
    )

    MAX_CONTENT_LENGTH = 1024 * 1024        
