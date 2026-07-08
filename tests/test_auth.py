from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_register():
    response = client.post(
        "/auth/register",
        json={
            "username": "pytest_admin",
            "email": "pytest_admin@gmail.com",
            "password": "Admin@123",
            "role": "Admin"
        }
    )

    assert response.status_code in [200, 400]


def test_login():
    response = client.post(
        "/auth/login",
        json={
            "email": "pytest_admin@gmail.com",
            "password": "Admin@123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()