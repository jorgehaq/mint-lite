import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.apps.metrics.service import MetricsService
from app.apps.metrics.router import get_service

class _DummyMetrics(MetricsService):
    async def users_count(self, tenant: str):
        return {"tenant": tenant, "user_count": 3}

def _get_dummy_service():
    return _DummyMetrics()

@pytest.fixture(autouse=True)
def override_dependency():
    app.dependency_overrides[get_service] = _get_dummy_service
    yield
    app.dependency_overrides.clear()

client = TestClient(app)

def test_users_count():
    r = client.get("/api/v1/metrics/alpha/users")
    assert r.status_code == 200
    body = r.json()
    assert body["tenant"] == "alpha"
    assert body["user_count"] == 3

def test_general_metrics():
    r = client.get("/api/v1/metrics/alpha")
    assert r.status_code == 200
    body = r.json()
    assert body["tenant"] == "alpha"
    assert body["metrics"]["users"] == 3