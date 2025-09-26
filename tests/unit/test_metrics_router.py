import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.apps.metrics.service import MetricsService

client = TestClient(app)

class _DummyMetrics(MetricsService):
    async def users_count(self, tenant: str):
        return {"tenant": tenant, "user_count": 3}

@pytest.fixture(autouse=True)
def patch_metrics(monkeypatch):
    def _get_service():
        return _DummyMetrics()
    monkeypatch.setattr("app.apps.metrics.router.get_service", _get_service)

def test_users_count():
    r = client.get("/api/v1/metrics/alpha/users")
    assert r.status_code == 200
    body = r.json()
    assert body["tenant"] == "alpha"
    assert body["user_count"] == 3