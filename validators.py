"""Validation utilities for input data."""
import re
import ipaddress
from typing import Optional


def validate_ip(ip: str) -> tuple[bool, Optional[str]]:
    """
    Validate IP address format.
    Returns (is_valid, error_message).
    """
    try:
        ipaddress.ip_address(ip)
        return True, None
    except ValueError:
        return False, f"Invalid IP address format: {ip}"


def validate_phone(phone: str) -> tuple[bool, Optional[str]]:
    """
    Basic phone number validation.
    Returns (is_valid, error_message).
    """
    # Remove common formatting
    cleaned = re.sub(r'[\s\-\(\)]', '', phone)
    
    # Check if it's a valid international format
    if not re.match(r'^\+?\d{7,15}$', cleaned):
        return False, f"Invalid phone number format: {phone}"
    
    return True, None


def sanitize_string(value: str, max_length: int = 255) -> str:
    """Sanitize string input to prevent injection attacks."""
    # Remove null bytes and control characters
    sanitized = re.sub(r'[\x00-\x1F\x7F]', '', value)
    return sanitized[:max_length]
