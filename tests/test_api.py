from fastapi.testclient import TestClient

from app.database.connection import create_tables
from app.main import app

create_tables()
client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_start_interview() -> None:
    created = client.post(
        "/api/interviews",
        json={
            "candidate_name": "Test Candidate",
            "target_role": "Python Developer",
            "experience_level": "Fresher",
            "interview_mode": "text",
        },
    )
    assert created.status_code == 200
    session_id = created.json()["session_id"]
    started = client.post(f"/api/interviews/{session_id}/start")
    assert started.status_code == 200
    assert started.json()["progress"]["total"] >= 1


def test_video_interview_does_not_silently_switch_to_text() -> None:
    created = client.post(
        "/api/interviews",
        json={
            "candidate_name": "Video Candidate",
            "target_role": "Product Designer",
            "experience_level": "Fresher",
            "interview_mode": "video",
        },
    )
    assert created.status_code == 200
    started = client.post(f"/api/interviews/{created.json()['session_id']}/start")
    assert started.status_code == 200
    assert started.json()["status"] == "active"
    assert "question" in started.json()
