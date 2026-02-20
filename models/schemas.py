from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional, Dict, Any
import re


class VerificationRequest(BaseModel):
    ip: str = Field(..., description="IP address to check", min_length=7, max_length=45)
    email: EmailStr = Field(..., description="Email address to verify")
    phone: str = Field(..., description="Phone number to verify", min_length=7, max_length=20)
    country: str = Field(..., description="Two-letter country code (ISO 3166-1 alpha-2)", min_length=2, max_length=2)
    device: Dict[str, Any] = Field(..., description="Device fingerprint data")
    
    @field_validator('ip')
    @classmethod
    def validate_ip(cls, v: str) -> str:
        """Validate IP address format."""
        import ipaddress
        try:
            ipaddress.ip_address(v)
        except ValueError:
            raise ValueError(f"Invalid IP address: {v}")
        return v
    
    @field_validator('phone')
    @classmethod
    def validate_phone(cls, v: str) -> str:
        """Basic phone validation."""
        cleaned = re.sub(r'[\s\-\(\)]', '', v)
        if not re.match(r'^\+?\d{7,15}$', cleaned):
            raise ValueError(f"Invalid phone format: {v}")
        return v

    @field_validator('country')
    @classmethod
    def validate_country(cls, v: str) -> str:
        """Validate country code format."""
        if not re.match(r'^[A-Z]{2}$', v.upper()):
            raise ValueError(f"Invalid country code: {v}")
        return v.upper()


class CheckResult(BaseModel):
    name: str
    score: int = Field(..., ge=0, le=100, description="Risk score from 0-100")
    details: Optional[Dict[str, Any]] = None


class VerificationResponse(BaseModel):
    overall_score: int = Field(..., ge=0, le=100, description="Overall risk score")
    decision: str = Field(..., pattern="^(APPROVE|REVIEW|REJECT)$")
    checks: Dict[str, CheckResult]

