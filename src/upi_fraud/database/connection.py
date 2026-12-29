"""Connection."""
# It'll be used to connect to the PostgreSQL database using SQLAlchemy.


import os
from functools import lru_cache

from sqlalchemy import URL, create_engine, text
from sqlalchemy.engine import Engine


def get_database_url() -> URL:
    """Build the PostgreSQL connection URL from environment variables."""

    password = os.getenv("DB_PASSWORD")

    if not password:
        raise RuntimeError(
            "DB_PASSWORD environment variable is not configured."
        )

    return URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("DB_USER", "postgres"),
        password=password,
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv(
            "DB_NAME",
            "upi_fraud_intelligence",
        ),
    )


@lru_cache(maxsize=1)
def get_engine() -> Engine:
    """Create and reuse the SQLAlchemy database engine."""

    engine = create_engine(
        get_database_url(),
        pool_size=5,
        max_overflow=10,
        pool_pre_ping=True,
        pool_recycle=1800,
        echo=False,
    )

    return engine


def test_database_connection() -> bool:
    """Check whether PostgreSQL is accessible."""

    engine = get_engine()

    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return result.scalar_one() == 1
