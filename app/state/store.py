from collections import deque

WINDOW_SIZE = 60

# store per symbol
market_state = {}

def init_symbol(symbol):
    if symbol not in market_state:
        market_state[symbol] = {
            "prices": deque(),
            "latest_price": None
        }

def update_price(symbol, price, timestamp):
    init_symbol(symbol)
    
    state = market_state[symbol]
    now = timestamp / 1000

    state["latest_price"] = price
    state["prices"].append((now, price))

    while state["prices"] and now - state["prices"][0][0] > WINDOW_SIZE:
        state["prices"].popleft()

def get_prices(symbol):
    init_symbol(symbol)
    return list(market_state[symbol]["prices"])

def get_latest_price(symbol):
    init_symbol(symbol)
    return market_state[symbol]["latest_price"]