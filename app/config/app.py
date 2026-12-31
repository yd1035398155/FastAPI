"""Application configuration read from environment variables."""

import os

APP_NAME: str = os.getenv("APP_NAME", "fastapiproject")
DEBUG: bool = os.getenv("DEBUG", "false").lower() in {"1", "true", "yes"}
