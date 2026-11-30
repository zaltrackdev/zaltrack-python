"""Use the asyncio client."""

import asyncio

from zaltrack import AsyncZalTrackClient


async def main() -> None:
    async with AsyncZalTrackClient() as client:  # reads ZALTRACK_API_KEY
        response = await client.search_zalando(query="nike trainers")
        print(response.data)


asyncio.run(main())
