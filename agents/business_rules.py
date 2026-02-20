from typing import Dict, Any


def apply_business_rules(checks: Dict[str, dict]) -> Dict[str, Any]:
    """Combine check scores and apply weights to compute overall risk."""
    weights = {
        "ip": 0.25,
        "email": 0.2,
        "phone": 0.15,
        "device": 0.2,
        "kyc": 0.1,
        "aml": 0.05,
        "db": 0.25,
    }

    # Calculate weighted score
    total = 0.0
    for k, v in checks.items():
        w = weights.get(k, 0.1)
        score = v.get("score", 0)
        total += score * w

    overall = int(min(max(total, 0), 100))

    # Determine decision based on risk score
    decision = "APPROVE"
    if overall >= 70:
        decision = "REJECT"
    elif overall >= 40:
        decision = "REVIEW"

    return {"overall": overall, "decision": decision}
