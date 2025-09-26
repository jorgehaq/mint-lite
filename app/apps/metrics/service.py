from fastapi import HTTPException
from app.core.db import DB

class MetricsService:
    def __init__(self):
        self.pool = None

    async def _pool(self):
        if not self.pool:
            self.pool = await DB.init()
        return self.pool

    async def users_count(self, tenant: str) -> dict:
        schema = f"tenant_{tenant}"
        sql = f'SELECT COUNT(*)::int AS c FROM {schema}.users'
        async with (await self._pool()).acquire() as conn:
            try:
                row = await conn.fetchrow(sql)
            except Exception as e:
                raise HTTPException(status_code=400, detail=f"metrics failed: {e}")
        return {"tenant": tenant, "user_count": row["c"]}