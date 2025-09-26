from fastapi import FastAPI
from fastapi.responses import ORJSONResponse
from app.core.config import get_settings
from app.core.db import lifespan
from app.apps.tenants.router import router as tenants_router
from app.apps.metrics.router import router as metrics_router

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    default_response_class=ORJSONResponse,
    lifespan=lifespan,
)

@app.get("/api/health")
async def health():
    return {"status": "ok", "service": settings.APP_NAME}

app.include_router(tenants_router)
app.include_router(metrics_router)