from fastapi import FastAPI, HTTPException
from models.schemas import VerificationRequest, VerificationResponse, CheckResult
import asyncio
from contextlib import asynccontextmanager

from agents import ip_check, email_check, phone_check, device_fingerprint, kyc_check, aml_screening, db_lookup, business_rules


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle - startup and shutdown."""
    # Startup
    yield
    # Shutdown
    try:
        await db_lookup.close_db()
    except Exception as e:
        print(f"Error closing database: {e}")


app = FastAPI(
    title="Fraud Prevention & Identity Verification Agent",
    description="Real-time fraud detection and identity verification API",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "service": "Fraud Prevention Agent"}


@app.post("/verify", response_model=VerificationResponse)
async def verify(req: VerificationRequest):
    """
    Verify user identity and assess fraud risk.
    
    Runs multiple checks in parallel:
    - IP geolocation & VPN detection
    - Email verification & risk scoring
    - Phone number verification
    - Device fingerprinting
    - KYC verification
    - AML/sanctions screening
    - Historical fraud database lookup
    
    Returns overall risk score (0-100) and decision (APPROVE/REVIEW/REJECT).
    """
    # Run all checks in parallel
    tasks = {
        "ip": asyncio.create_task(ip_check.check_ip(req.ip, req.country)),
        "email": asyncio.create_task(email_check.check_email(req.email)),
        "phone": asyncio.create_task(phone_check.check_phone(req.phone, req.country)),
        "device": asyncio.create_task(device_fingerprint.check_device(req.device)),
        "kyc": asyncio.create_task(kyc_check.check_kyc({"email": req.email, "phone": req.phone})),
        "aml": asyncio.create_task(aml_screening.check_aml(req.email)),
        "db": asyncio.create_task(db_lookup.check_db(req.email, req.ip, req.phone)),
    }

    results = {}
    for name, task in tasks.items():
        try:
            res = await task
            results[name] = res
        except Exception as e:
            # Log error and use safe default score
            print(f"Error in {name} check: {str(e)}")
            results[name] = {"score": 50, "details": {"error": str(e)}}

    # Compute overall risk score and decision
    br = business_rules.apply_business_rules(results)

    # Format response
    checks_out = {}
    for k, v in results.items():
        checks_out[k] = CheckResult(
            name=k, 
            score=v.get("score", 0), 
            details=v.get("details")
        )

    return VerificationResponse(
        overall_score=br["overall"], 
        decision=br["decision"], 
        checks=checks_out
    )
