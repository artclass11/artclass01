from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "project": "gatherwell"}


def test_home_serves_gatherwell_builder():
    response = client.get("/")
    assert response.status_code == 200
    assert "Make room for" in response.text


def test_checklist_covers_arrival_and_host_contact():
    response = client.get("/api/v1/checklist")
    assert response.status_code == 200
    items = response.json()["items"]
    assert any("arrive" in item for item in items)
    assert any("host" in item for item in items)


def test_access_brief_validation_does_not_store_or_publish():
    response = client.post(
        "/api/v1/access-brief",
        json={"event_name": "Community print workshop"},
    )
    assert response.status_code == 200
    assert response.json()["readiness"] == "needs-details"
    assert response.json()["missing_details"] == ["event_date", "venue", "arrival"]
    assert response.json()["stored"] is False


def test_access_brief_rejects_unexpected_fields():
    response = client.post(
        "/api/v1/access-brief",
        json={"event_name": "Community print workshop", "private_note": "unexpected"},
    )
    assert response.status_code == 422


def test_access_brief_rejects_invalid_date_and_oversized_content():
    invalid_date = client.post(
        "/api/v1/access-brief",
        json={"event_name": "Community print workshop", "event_date": "tomorrow"},
    )
    oversized = client.post(
        "/api/v1/access-brief",
        json={"event_name": "x" * 121},
    )
    assert invalid_date.status_code == 422
    assert oversized.status_code == 422


def test_complete_access_brief_is_ready_for_review_not_published():
    response = client.post(
        "/api/v1/access-brief",
        json={
            "event_name": "Community print workshop",
            "event_date": "2026-12-13",
            "venue": "Aster Commons",
            "arrival": "Use the garden entrance.",
        },
    )
    assert response.status_code == 200
    assert response.json()["readiness"] == "ready-to-review"
    assert response.json()["missing_details"] == []
    assert response.json()["stored"] is False


def test_mcp_tools_validate_without_publishing():
    from gatherwell_mcp.server import access_brief_checklist, validate_access_brief

    checklist = access_brief_checklist()
    result = validate_access_brief("Community print workshop")
    assert any("arrive" in item for item in checklist["items"])
    assert result["readiness"] == "needs-details"
    assert result["stored"] is False
