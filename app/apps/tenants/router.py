from fastapi import APIRouter, Depends
from app.apps.tenants.models import TenantCreate
from app.apps.tenants.service import TenantService

router = APIRouter(prefix="/api/v1/tenants", tags=["tenants"])

def get_service():
    return TenantService()

@router.post("", summary="Create tenant (schema-per-tenant)")
async def create_tenant(payload: TenantCreate, svc: TenantService = Depends(get_service)):
    return await svc.create_tenant(payload.name)

@router.get("", summary="List tenants")
async def list_tenants(svc: TenantService = Depends(get_service)):
    return {"tenants": await svc.list_tenants()}