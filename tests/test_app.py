import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_home(client):
    response = client.get("/")
    assert response.status_code == 200

def test_create_client(client):
    response = client.post("/client", json={
        "name": "Shashwat",
        "age": 23,
        "weight": 60,
        "goal": "Muscle Gain"
    })

    assert response.status_code == 200

def test_get_clients(client):
    response = client.get("/clients")
    assert response.status_code == 200