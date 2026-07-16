from fastapi.testclient import TestClient
from unittest.mock import patch

with patch("app.llm.generate_response", return_value="Test response"):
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