from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import NullPool
from app.models import Base
import os
from dotenv import load_dotenv

load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL")
DATABASE_URL_POOLER = os.getenv("DATABASE_URL_POOLER")

# Use pooler if available, otherwise regular connection
DB_URL = DATABASE_URL_POOLER if DATABASE_URL_POOLER else DATABASE_URL

if not DB_URL:
    raise ValueError("DATABASE_URL environment variable is not set!")

# SSL is required for Supabase
if "supabase" in DB_URL and "sslmode" not in DB_URL:
    DB_URL += "?sslmode=require"

# Create engine optimized for Supabase
engine = create_engine(
    DB_URL,
    poolclass=NullPool,
    pool_pre_ping=True,
    echo=False,
    connect_args={
        "sslmode": "require",
        "connect_timeout": 10,
    }
)

# Create session maker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Create all database tables"""
    try:
        Base.metadata.create_all(bind=engine)
        print("✓ Database tables created successfully!")
        return True
    except Exception as e:
        print(f"✗ Error creating tables: {e}")
        return False

def get_db():
    """Dependency for getting database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_connection():
    """Test database connection"""
    try:
        db = SessionLocal()
        # Use text() for raw SQL
        db.execute(text("SELECT 1"))
        db.close()
        print("✓ Database connection successful!")
        return True
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        return False

def drop_all_tables():
    """Drop all tables (use with caution!)"""
    Base.metadata.drop_all(bind=engine)
    print("✓ All tables dropped!")