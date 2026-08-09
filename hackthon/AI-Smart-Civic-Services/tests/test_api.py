from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_analytics_summary_endpoint():
    response = client.get("/analytics/summary")
    assert response.status_code == 200
    payload = response.json()
    assert "summary" in payload
    assert "total_complaints" in payload["summary"]
    assert "categories" in payload["summary"]
    assert "priorities" in payload["summary"]
    assert "statuses" in payload["summary"]


def test_update_complaint_endpoint():
    create_response = client.post(
        "/complaints/",
        json={"title": "Water leak", "description": "Water leakage in local street", "ward": "Ward 3"},
    )
    complaint_id = create_response.json()["id"]
    update_response = client.patch(
        f"/complaints/{complaint_id}",
        json={"status": "in_progress", "assigned_department": "Water Works"},
    )
    assert update_response.status_code == 200
    assert update_response.json()["status"] == "in_progress"
