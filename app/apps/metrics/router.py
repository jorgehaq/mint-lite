from fastapi import APIRouter, Depends
from app.apps.metrics.service import MetricsService

router = APIRouter(prefix="/api/v1/metrics", tags=["metrics"])

def get_service():
    return MetricsService()

@router.get("/{tenant}/users", summary="Users count per tenant")
async def users_count(tenant: str, svc: MetricsService = Depends(get_service)):
    return await svc.users_count(tenant)