from fastapi.testclient import TestClient
from core.api_server import app

client = TestClient(app)


def test_clean_health_endpoint():
    res = client.get("/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert body["service"] == "remi-enterprise-clean"


def test_clean_orchestrate_endpoint():
    res = client.post("/api/v1/orchestrate", json={"task": "verificar estado orbital"})
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "SUCCESS"
    assert body["tarea"] == "verificar estado orbital"
