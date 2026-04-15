import csv
import os
from datetime import datetime

FILE_PATH = "data/market_data.csv"

# ensure folder exists
os.makedirs("data", exist_ok=True)

# 🧠 track last logged time per symbol
last_logged = {}


def should_log(symbol, interval=2):
    now = datetime.utcnow().timestamp()

    if symbol not in last_logged:
        last_logged[symbol] = now
        return True

    if now - last_logged[symbol] >= interval:
        last_logged[symbol] = now
        return True

    return False


def write_row(symbol, price, features):
    file_exists = os.path.isfile(FILE_PATH)

    with open(FILE_PATH, mode="a", newline="") as file:
        writer = csv.writer(file)

        # write header once
        if not file_exists:
            writer.writerow([
                "timestamp",
                "symbol",
                "price",
                "price_change",
                "volatility",
                "mean_price"
            ])

        writer.writerow([
            datetime.utcnow().isoformat(),
            symbol,
            price,
            features["price_change"] if features else None,
            features["volatility"] if features else None,
            features["mean_price"] if features else None
        ])