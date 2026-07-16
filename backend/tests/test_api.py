import sys
from pathlib import Path
from unittest.mock import MagicMock

# Make backend importable
sys.path.append(str(Path(__file__).resolve().parent.parent))

# Mock the OpenAI SDK before importing the app
sys.modules["openai"] = MagicMock()

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_empty_message():
    response = client.post(
        "/chat",
        json={"message": ""}
    )

    assert response.status_code == 200
    assert response.json()["response"] == "Please enter a message."