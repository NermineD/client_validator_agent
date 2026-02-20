from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import text
from config import settings


# Create engine with proper configuration
engine = create_async_engine(
    settings.DATABASE_URL, 
    echo=False,
    pool_pre_ping=True,  # Verify connections before using
    pool_size=5,
    max_overflow=10
)
AsyncSessionLocal = async_sessionmaker(
    engine, 
    expire_on_commit=False, 
    class_=AsyncSession
)


async def check_db(email: str, ip: str, phone: str) -> dict:
    """Query historical fraud data. Returns a risk score based on past incidents."""
    score = 0
    details = {"hits": []}
    try:
        async with AsyncSessionLocal() as session:
            # Using parameterized queries to prevent SQL injection
            q = text("""
                SELECT incident_type, COUNT(*) as cnt 
                FROM fraud_logs 
                WHERE email=:email OR ip=:ip OR phone=:phone 
                GROUP BY incident_type
            """)
            res = await session.execute(q, {"email": email, "ip": ip, "phone": phone})
            rows = res.fetchall()
            for r in rows:
                details["hits"].append({"type": r[0], "count": r[1]})
                score += r[1] * 20
    except Exception as e:
        details["error"] = str(e)
        # Return moderate score on DB error to avoid false negatives
        score = 25
    
    return {"score": min(score, 100), "details": details}


async def close_db():
    """Close database connections gracefully."""
    await engine.dispose()
