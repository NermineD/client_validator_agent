async def check_email(email: str) -> dict:
    """Check email for risk indicators."""
    # Placeholder: integrate with real email verification/risk API
    # Simple heuristic checks
    score = 0
    details = {"email": email}

    email_lower = email.lower()
    
    # Free email providers - slight risk increase
    if email_lower.endswith("@gmail.com") or email_lower.endswith("@yahoo.com"):
        score += 10
    
    # Plus addressing can indicate account cycling
    if "+" in email:
        score += 5
    
    # Disposable domain list (very short)
    disposable = ["mailinator.com", "10minutemail.com", "guerrillamail.com", "tempmail.com"]
    if any(email_lower.endswith("@" + d) for d in disposable):
        score += 80

    return {"score": min(score, 100), "details": details}
