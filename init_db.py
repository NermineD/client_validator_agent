"""Database initialization script."""
import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text
from config import settings


async def init_db():
    """Create database tables if they don't exist."""
    engine = create_async_engine(settings.DATABASE_URL, echo=True)
    
    async with engine.begin() as conn:
        # Create fraud_logs table
        await conn.execute(text("""
            CREATE TABLE IF NOT EXISTS fraud_logs (
                id SERIAL PRIMARY KEY,
                email VARCHAR(255),
                ip VARCHAR(45),
                phone VARCHAR(20),
                incident_type VARCHAR(50),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # Create indexes
        await conn.execute(text("""
            CREATE INDEX IF NOT EXISTS idx_fraud_email ON fraud_logs(email)
        """))
        await conn.execute(text("""
            CREATE INDEX IF NOT EXISTS idx_fraud_ip ON fraud_logs(ip)
        """))
        await conn.execute(text("""
            CREATE INDEX IF NOT EXISTS idx_fraud_phone ON fraud_logs(phone)
        """))
        
        print("✓ Database tables created successfully")
    
    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(init_db())
