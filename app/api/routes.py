from fastapi import APIRouter, Query
from app.features.compute import compute_features
from app.risk.logic import get_risk_signal
from app.state.store import get_latest_price

router = APIRouter()

VALID_SYMBOLS = ["BTCUSDT", "ETHUSDT"]


@router.get("/risk-signal")
def risk_signal(symbol: str = Query("BTCUSDT")):
    try:
        symbol = symbol.upper()

        # 🔒 Validate symbol
        if symbol not in VALID_SYMBOLS:
            return {
                "error": f"Invalid symbol: {symbol}",
                "supported": VALID_SYMBOLS
            }

        # 📊 Get data
        features = compute_features(symbol)
        risk = get_risk_signal(features)
        price = get_latest_price(symbol)

        # ⏳ No data yet (startup phase)
        if price is None:
            return {
                "symbol": symbol,
                "price": None,
                "features": None,
                "risk_level": "UNKNOWN",
                "action": "Waiting for data",
                "confidence": 0.0
            }

        # ✅ Normal response
        return {
            "symbol": symbol,
            "price": price,
            "features": features,
            **risk
        }

    except Exception as e:
        return {
            "error": str(e),
            "risk_level": "UNKNOWN"
        }


# ❤️ Health check endpoint (important for production)
@router.get("/health")
def health():
    return {"status": "running"}