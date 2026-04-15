import asyncio
import uvicorn
from app.streaming.binance_ws import stream_prices

async def main():
    asyncio.create_task(stream_prices())
    config = uvicorn.Config("app.main:app", host="0.0.0.0", port=8000)
    server = uvicorn.Server(config)
    await server.serve()

if __name__ == "__main__":
    asyncio.run(main())