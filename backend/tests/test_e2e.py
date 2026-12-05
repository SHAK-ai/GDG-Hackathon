from fastapi.testclient import TestClient
from app.main import app

def test_local_learning_flow():
    with TestClient(app) as client:
        email = "test-flow@example.com"
        registration = client.post("/api/auth/register", json={"email": email, "password": "Strong-password-123"})
        if registration.status_code == 409:
            registration = client.post("/api/auth/login", json={"email": email, "password": "Strong-password-123"})
        assert registration.status_code == 200
        headers = {"Authorization": f"Bearer {registration.json()['access_token']}"}
        session = client.post("/api/sessions", headers=headers, json={"topic": "Newton's Second Law", "difficulty": "beginner"})
        assert session.status_code == 200
        evaluation = client.post(f"/api/sessions/{session.json()['id']}/evaluate", headers=headers, json={"answer": "Force equals mass times acceleration"})
        assert evaluation.status_code == 200
        assert evaluation.json()["score"] == 1.0
