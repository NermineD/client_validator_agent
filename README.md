# Fraud Prevention & Identity Verification Agent

A real-time fraud detection and identity verification API built with FastAPI. This service runs parallel checks across multiple verification systems to compute a comprehensive risk score.

## Features

- **IP Intelligence**: Geolocation, VPN/proxy detection
- **Email Verification**: Risk scoring and disposable email detection
- **Phone Verification**: Format validation and risk assessment
- **Device Fingerprinting**: Bot detection and suspicious device characteristics
- **KYC Integration**: Identity verification (placeholder for provider integration)
- **AML Screening**: Sanctions and watchlist checks
- **Historical Data**: Database lookup for past fraud incidents
- **Risk Scoring**: Weighted scoring algorithm with configurable business rules

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and database credentials
   ```

## Running the Application

Development mode:
```bash
uvicorn main:app --reload
```

Production mode:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

### POST /verify

Verify user identity and assess fraud risk.

**Request Body:**
```json
{
  "ip": "192.168.1.1",
  "email": "user@example.com",
  "phone": "+1234567890",
  "device": {
    "userAgent": "Mozilla/5.0...",
    "timezone": "America/New_York"
  }
}
```

**Response:**
```json
{
  "overall_score": 25,
  "decision": "APPROVE",
  "checks": {
    "ip": {"name": "ip", "score": 10, "details": {...}},
    "email": {"name": "email", "score": 10, "details": {...}},
    ...
  }
}
```

**Decisions:**
- `APPROVE`: Risk score < 40
- `REVIEW`: Risk score 40-69
- `REJECT`: Risk score >= 70

## Configuration

Edit `config.py` or set environment variables:

- `DATABASE_URL`: PostgreSQL connection string
- `FINGERPRINTJS_API_KEY`: FingerprintJS API key
- `EMAIL_VERIFICATION_API_KEY`: Email verification service key
- `PHONE_VERIFICATION_API_KEY`: Phone verification service key

## Security Notes

⚠️ **Important Security Considerations:**

1. **Never commit `.env` file** - Contains sensitive credentials
2. **Use strong database passwords** - Change default credentials
3. **Enable HTTPS in production** - Use reverse proxy (nginx/Caddy)
4. **Rate limiting recommended** - Prevent abuse
5. **Input validation enforced** - All inputs are validated
6. **Parameterized queries used** - SQL injection protection

## Database Setup

Create the PostgreSQL database and table:

```sql
CREATE DATABASE frauddb;

CREATE TABLE fraud_logs (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255),
    ip VARCHAR(45),
    phone VARCHAR(20),
    incident_type VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_fraud_email ON fraud_logs(email);
CREATE INDEX idx_fraud_ip ON fraud_logs(ip);
CREATE INDEX idx_fraud_phone ON fraud_logs(phone);
```

## Development

Run tests:
```bash
pytest
```

Format code:
```bash
black .
```

## License

MIT License
