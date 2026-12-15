"""Configuration loaded from environment / .env file."""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Base URL of the Horilla backend, e.g. http://localhost:8000/api/v1
API_BASE_URL = os.getenv("HRM_API_BASE_URL", "http://localhost:8000/api/v1").rstrip("/")

# JWT refresh token for the dedicated agent account. The server exchanges it
# for short-lived access tokens automatically (access = 60 min, refresh = 30d).
AGENT_REFRESH_TOKEN = os.getenv("HRM_AGENT_REFRESH_TOKEN", "")

# Optional: static access token if you prefer not to auto-refresh.
AGENT_ACCESS_TOKEN = os.getenv("HRM_AGENT_ACCESS_TOKEN", "")

MCP_HOST = os.getenv("MCP_HOST", "0.0.0.0")
MCP_PORT = int(os.getenv("MCP_PORT", "8765"))
