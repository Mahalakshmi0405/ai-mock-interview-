from fastapi.testclient import TestClient

from app.database.connection import create_tables
from app.main import app

create_tables()
client = TestClient(app)


def test_signup_login_and_wrong_password() -> None:
    email = "professional.user@example.com"
    signup = client.post(
        "/api/auth/signup",
        json={
            "full_name": "Professional User",
            "email": email,
            "password": "Secure123",
        },
    )
    assert signup.status_code in (200, 409)

    wrong = client.post(
        "/api/auth/login",
        json={"email": email, "password": "WrongPassword1"},
    )
    assert wrong.status_code == 401
    assert "Incorrect" in wrong.json()["detail"]

    login = client.post(
        "/api/auth/login",
        json={"email": email, "password": "Secure123"},
    )
    assert login.status_code == 200
    assert login.json()["session_token"]
