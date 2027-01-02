
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "ATF Team 98 To-Do App",
        "status": "Application initialized"
    }


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_users_route_exists():
    response = client.post("/users/")

    assert response.status_code == 422


def test_tasks_route_exists():
    response = client.get("/tasks/lists/999999")

    assert response.status_code == 404
