import asyncio
import json

from redis.asyncio import Redis
from core.config import settings

reds = settings.redis


class Cache:
    def __init__(self):
        self.redis = Redis(host=reds.REDIS_HOST, port=reds.PORT, decode_responses=True)
        self.cache_ttl: int = reds.cache_ttl

    async def add_cache(self, key: str, value: list[dict]) -> None:
        await self.redis.set(key, json.dumps(value), ex=self.cache_ttl)


    async def get_cache(self, key: str) -> dict:
        if (raw := await self.redis.get(key)) is not None:
            return json.loads(raw)

    async def delete_cache(self, key: str) -> None:
        return await self.redis.delete(key)



# cache = Cache()
# async def main():
#     cache = Cache()
#     print(await cache.get_cache("key.task"))
      
# asyncio.run(main())


    

