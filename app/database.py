from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

# Prefer pooler URL if set (avoids DNS/IPv6 issues: direct db.xxx.supabase.co often has IPv6-only)
_db_url = (settings.DATABASE_POOLER_URL or "").strip() or settings.DATABASE_URL
# Ensure SSL for Supabase
if "sslmode" not in _db_url and ("supabase.co" in _db_url or "pooler.supabase.com" in _db_url):
    _db_url = f"{_db_url}?sslmode=require" if "?" not in _db_url else f"{_db_url}&sslmode=require"

# Create database engine
engine = create_engine(
    _db_url,
    pool_pre_ping=True,   # Verify connections before using
    pool_size=10,         # Number of connections to maintain
    max_overflow=20,      # Additional connections if pool is exhausted
    connect_args={"connect_timeout": 10},  # Clearer timeout on connection issues
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create base class for models
Base = declarative_base()


def get_db():
    """
    Dependency function to get database session.
    Yields a database session and ensures it's closed after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
