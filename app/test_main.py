from main import app


def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_index_returns_version(monkeypatch):
    monkeypatch.setenv("APP_VERSION", "abc1234")
    monkeypatch.setenv("APP_ENV", "dev")
    client = app.test_client()
    data = client.get("/").get_json()
    assert data["version"] == "abc1234"
    assert data["environment"] == "dev"
