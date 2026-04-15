import numpy as np
from app.state.store import get_prices

def compute_features(symbol):
    data = get_prices(symbol)

    if len(data) < 2:
        return None

    prices = np.array([p for _, p in data])

    return {
        "price_change": (prices[-1] - prices[0]) / prices[0] * 100,
        "volatility": np.std(prices),
        "mean_price": np.mean(prices)
    }