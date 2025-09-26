import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.apps.tenants.service import TenantService

client = TestClient(app)

class _DummySvc(TenantService):
    async def create_tenant(self, name: str):
        return {"schema": f"tenant_{name}"}
    async def list_tenants(self):
        return ["tenant_alpha", "tenant_beta"]

@pytest.fixture(autouse=True)
def patch_service(monkeypatch):
    def _get_service():
        return _DummySvc()
    monkeypatch.setattr("app.apps.tenants.router.get_service", _get_service)

def test_create_tenant():
    r = client.post("/api/v1/tenants", json={"name": "alpha"})
    assert r.status_code == 200
    assert r.json()["schema"] == "tenant_alpha"

def test_list_tenants():
    r = client.get("/api/v1/tenants")
    assert r.status_code == 200
    assert r.json()["tenants"] == ["tenant_alpha", "tenant_beta"]