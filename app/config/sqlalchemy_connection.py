"""SQLAlchemy engine and per-request sessions."""

from collections.abc import Iterator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.config.app import DEBUG
from app.config.database import DATABASE_URL

# Connections are opened lazily, so the app starts even if the database is down.
# pool_pre_ping replaces connections the server has dropped while idle.
engine = create_engine(DATABASE_URL, echo=DEBUG, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def get_db() -> Iterator[Session]:
    """Yield a session for one request and close it when the request ends."""
    with SessionLocal() as session:
        yield session
