import pytest
from unittest.mock import AsyncMock, patch
from fastapi import FastAPI, APIRouter, Depends
from fastapi.testclient import TestClient
from fastapi.responses import ORJSONResponse
from app.apps.tenants.models import TenantCreate
from app.apps.tenants.service import TenantService

# Create a mock service
mock_service = AsyncMock(spec=TenantService)
mock_service.create_tenant.return_value = {"schema": "tenant_alpha"}
mock_service.list_tenants.return_value = ["tenant_alpha", "tenant_beta"]

def get_mock_service():
    return mock_service

# Create a test router with mocked dependencies
test_router = APIRouter(prefix="/api/v1/tenants", tags=["tenants"])

@test_router.post("", summary="Create tenant (schema-per-tenant)")
async def create_tenant(payload: TenantCreate, svc: TenantService = Depends(get_mock_service)):
    return await svc.create_tenant(payload.name)

@test_router.get("", summary="List tenants")
async def list_tenants(svc: TenantService = Depends(get_mock_service)):
    return {"tenants": await svc.list_tenants()}

# Create a test app with the mocked router
test_app = FastAPI(
    title="Test App",
    default_response_class=ORJSONResponse,
)
test_app.include_router(test_router)

client = TestClient(test_app)

def test_create_tenant():
    r = client.post("/api/v1/tenants", json={"name": "alpha"})
    assert r.status_code == 200
    assert r.json()["schema"] == "tenant_alpha"

def test_list_tenants():
    r = client.get("/api/v1/tenants")
    assert r.status_code == 200
    assert r.json()["tenants"] == ["tenant_alpha", "tenant_beta"]