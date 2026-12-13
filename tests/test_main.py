from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_status_reports_the_server_is_alive():
    response = client.get("/status")

    assert response.status_code == 200
    assert response.json() == {"status": "it's alive"}


def test_workflow_list_is_empty():
    response = client.get("/v1/workflow")

    assert response.status_code == 200
    assert response.json() == []
