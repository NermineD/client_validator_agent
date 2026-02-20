# Quick Start Guide

## Setup (5 minutes)

1. **Install Python 3.10+** (if not installed)
   - Download from https://python.org

2. **Create virtual environment**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```powershell
   copy .env.example .env
   # Edit .env with your settings (optional for testing)
   ```

5. **Start the server**
   ```powershell
   uvicorn main:app --reload
   ```

6. **Test the API**
   Open another terminal and run:
   ```powershell
   python test_api.py
   ```

## Quick Test (No Database Required)

The API will work without a database! Database checks will gracefully fail with a moderate risk score.

For full functionality:
1. Install PostgreSQL
2. Update DATABASE_URL in .env
3. Run: `python init_db.py`

## API Documentation

Once running, visit:
- http://localhost:8000/docs - Interactive Swagger UI
- http://localhost:8000/redoc - ReDoc documentation

## Example Request

```bash
curl -X POST http://localhost:8000/verify \
  -H "Content-Type: application/json" \
  -d '{
    "ip": "8.8.8.8",
    "email": "test@example.com",
    "phone": "+12025551234",
    "device": {
      "userAgent": "Mozilla/5.0",
      "timezone": "America/New_York"
    }
  }'
```

## Troubleshooting

**Import errors?** Make sure you activated the virtual environment:
```powershell
.\venv\Scripts\activate
```

**Port already in use?** Change the port:
```powershell
uvicorn main:app --reload --port 8001
```

**Database errors?** The app works without DB - database checks will show errors but won't crash the app.
