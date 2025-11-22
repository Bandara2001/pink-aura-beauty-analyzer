# db.py
import os
from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

# Prefer environment variables for production. Example:
#   export DATABASE_URL="postgresql://user:pass@host:5432/dbname"
# For local sqlite fallback set DATABASE_URL to sqlite:///./pink_aura.db

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./pink_aura.db")

def get_engine() -> Engine:
    """
    Returns a SQLAlchemy engine for the configured DATABASE_URL.
    """
    engine = create_engine(DATABASE_URL, echo=False, future=True)
    return engine

def execute_sql(sql: str):
    engine = get_engine()
    with engine.connect() as conn:
        conn.execute(text(sql))
        conn.commit()
