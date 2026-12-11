from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "uptime_seconds" in data


def test_echo_endpoint():
    response = client.post("/echo", json={"message": "hello world"})
    assert response.status_code == 200
    data = response.json()
    assert data["received"] == "hello world"
    assert "processed_at" in data