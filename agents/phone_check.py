import re


async def check_phone(phone: str, expected_country: str = None) -> dict:
    """Check phone number format and characteristics."""
    # Placeholder: integrate with Twilio/Numverify
    score = 0
    details = {"phone": phone}

    # Remove common formatting characters
    cleaned = re.sub(r'[\s\-\(\)]', '', phone)
    
    # Check if it's mostly digits
    if not re.match(r'^\+?\d+$', cleaned):
        score += 60
        details["warning"] = "Invalid phone format"
    
    # US/Canada numbers are lower risk (example logic)
    if phone.startswith("+1"):
        score += 5
    
    # Check country code match (simplified logic)
    # Mapping common country codes to prefixes
    country_prefixes = {
        "US": "+1", "CA": "+1", "GB": "+44", "AU": "+61", 
        "DE": "+49", "FR": "+33", "IN": "+91", "JP": "+81",
        "CN": "+86", "BR": "+55", "MX": "+52"
    }
    
    if expected_country:
        prefix = country_prefixes.get(expected_country)
        if prefix:
            if not phone.startswith(prefix):
                # Try to handle cases where user might not add +
                if not phone.startswith(prefix.replace("+", "")):
                    score += 40
                    details["country_mismatch"] = f"Phone does not match country {expected_country}"
    
    # Too short numbers are suspicious
    if len(cleaned) < 10:
        score += 40
        details["warning"] = "Phone number too short"

    return {"score": min(score, 100), "details": details}
