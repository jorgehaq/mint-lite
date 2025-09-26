from fastapi import HTTPException
from app.core.db import DB

TENANT_SCHEMA_TEMPLATE = """
CREATE SCHEMA IF NOT EXISTS {schema};
CREATE TABLE IF NOT EXISTS {schema}.users (
    id SERIAL PRIMARY KEY,
    username TEXT NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT NOW()
);
"""

class TenantService:
    def __init__(self):
        self.pool = None

    async def _pool(self):
        if not self.pool:
            self.pool = await DB.init()
        return self.pool

    async def create_tenant(self, name: str) -> dict:
        schema = f"tenant_{name}"
        q = TENANT_SCHEMA_TEMPLATE.format(schema=schema)
        async with (await self._pool()).acquire() as conn:
            try:
                await conn.execute(q)
            except Exception as e:
                raise HTTPException(status_code=400, detail=f"tenant create failed: {e}")
        return {"schema": schema}

    async def list_tenants(self) -> list[str]:
        sql = "SELECT schema_name FROM information_schema.schemata WHERE schema_name LIKE 'tenant_%' ORDER BY 1"
        async with (await self._pool()).acquire() as conn:
            rows = await conn.fetch(sql)
        return [r["schema_name"] for r in rows]