import asyncio
import asyncpg
from redis.asyncio import Redis
from contextlib import asynccontextmanager
from app.core.config import get_settings

settings = get_settings()

class DB:
    pool: asyncpg.Pool | None = None

    @classmethod
    async def init(cls) -> asyncpg.Pool:
        if cls.pool is None:
            cls.pool = await asyncpg.create_pool(
                dsn=settings.POSTGRES_URL,
                min_size=1,
                max_size=10,
                command_timeout=10,
            )
        return cls.pool

    @classmethod
    async def close(cls):
        if cls.pool:
            await cls.pool.close()
            cls.pool = None

class Cache:
    client: Redis | None = None

    @classmethod
    async def init(cls) -> Redis:
        if cls.client is None:
            cls.client = Redis.from_url(settings.REDIS_URL, encoding="utf-8", decode_responses=True)
        return cls.client

    @classmethod
    async def close(cls):
        if cls.client:
            await cls.client.close()
            cls.client = None

@asynccontextmanager
async def lifespan(app):
    # Init connections
    await asyncio.gather(DB.init(), Cache.init())
    # Ensure base database exists (no-op if already created)
    async with (await DB.init()).acquire() as conn:
        await conn.execute("CREATE SCHEMA IF NOT EXISTS public;")
    yield
    # Shutdown
    await asyncio.gather(DB.close(), Cache.close())