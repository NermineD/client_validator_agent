from typing import Dict, Any


async def check_device(device: Dict[str, Any]) -> dict:
    """Check device fingerprint for suspicious characteristics."""
    # Placeholder for FingerprintJS server-side check
    score = 0
    details = {"device": device}

    # simple heuristics
    user_agent = device.get("userAgent", "")
    if user_agent and "bot" in user_agent.lower():
        score += 80
        details["warning"] = "Bot detected in user agent"
    
    # Headless browsers often use UTC or missing timezone
    timezone = device.get("timezone")
    if timezone in ("UTC", None, ""):
        score += 5

    return {"score": min(score, 100), "details": details}
