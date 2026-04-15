import asyncio
import json
import websockets

from app.state.store import update_price
from app.features.compute import compute_features
from app.data.collector import write_row, should_log

SYMBOLS = ["btcusdt", "ethusdt"]


def get_stream_url():
    streams = "/".join([f"{s}@trade" for s in SYMBOLS])
    return f"wss://stream.binance.com:9443/stream?streams={streams}"


async def stream_prices():
    while True:  # 🔁 auto-reconnect loop
        try:
            url = get_stream_url()
            print("Connecting to Binance WebSocket...")

            async with websockets.connect(url) as ws:
                print("Connected ✅")

                while True:
                    msg = await ws.recv()
                    data = json.loads(msg)

                    payload = data["data"]

                    symbol = payload["s"]        # e.g. BTCUSDT
                    price = float(payload["p"])
                    timestamp = payload["T"]

                    # 🧠 Update in-memory state
                    update_price(symbol, price, timestamp)

                    # 📊 Compute features
                    features = compute_features(symbol)

                    # 💾 Store data (with sampling)
                    if should_log(symbol):
                        write_row(symbol, price, features)

        except Exception as e:
            print(f"WebSocket error: {e}")
            print("Reconnecting in 5 seconds...")
            await asyncio.sleep(5)