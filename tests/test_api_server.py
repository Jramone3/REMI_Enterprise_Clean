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


def test_orchestrate_api_key_enforcement(monkeypatch):
    from fastapi.testclient import TestClient
    from core.api_server import app
    client = TestClient(app)

    monkeypatch.setenv("REMI_CLEAN_API_KEY", "clean-secret-123")
    r_unauth = client.post("/api/v1/orchestrate", json={"task": "ping"})
    assert r_unauth.status_code == 401

    r_wrong = client.post("/api/v1/orchestrate", json={"task": "ping"}, headers={"X-API-Key": "wrong"})
    assert r_wrong.status_code == 401

    r_ok = client.post("/api/v1/orchestrate", json={"task": "ping"}, headers={"X-API-Key": "clean-secret-123"})
    assert r_ok.status_code == 200
