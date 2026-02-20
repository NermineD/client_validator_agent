import httpx
from config import settings


async def check_ip(ip: str, expected_country: str = None) -> dict:
    """Check IP geolocation and VPN/proxy detection."""
    url = f"{settings.IP_API_URL}/{ip}"
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            r = await client.get(url)
            r.raise_for_status()  # Raise exception for bad status codes
            data = r.json()
    except httpx.HTTPError as e:
        return {"score": 50, "details": {"error": f"HTTP error: {str(e)}"}}
    except Exception as e:
        return {"score": 50, "details": {"error": str(e)}}

    score = 0
    details = {"data": data}

    if data.get("status") == "success":
        # simplistic rules
        if data.get("proxy") or data.get("hosting"):
            score += 70
        
        # Check against expected country
        detected_country = data.get("countryCode")
        if expected_country and detected_country and detected_country != expected_country:
            score += 50
            details["country_mismatch"] = f"IP is from {detected_country}, expected {expected_country}"
        
        if detected_country not in ("US", "CA", "GB", "AU"):
            score += 10
    else:
        # API returned failure status
        score = 30
        details["error"] = data.get("message", "Unknown error from IP API")

    return {"score": min(score, 100), "details": details}
