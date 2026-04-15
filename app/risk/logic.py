def get_risk_signal(features):
    if not features:
        return {
            "risk_level": "UNKNOWN",
            "action": "No data",
            "confidence": 0.0
        }

    change = abs(features["price_change"])
    vol = features["volatility"]

    # simple scoring function
    score = min(1.0, (change / 2) + (vol / 100))

    if change > 1:
        return {
            "risk_level": "HIGH",
            "action": "Reduce exposure",
            "confidence": round(score, 2)
        }

    if vol > 50:
        return {
            "risk_level": "MEDIUM",
            "action": "Trade cautiously",
            "confidence": round(score, 2)
        }

    return {
        "risk_level": "LOW",
        "action": "Normal trading",
        "confidence": round(score, 2)
    }