from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_page():
    assert client.get("/").status_code == 200

def test_crew_runs():
    response = client.post("/run", data={"topic": "retrieval"})
    assert response.status_code == 200
    assert "crew finished" in response.text
