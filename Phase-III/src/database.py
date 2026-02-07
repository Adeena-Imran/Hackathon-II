from sqlmodel import Session, create_engine, SQLModel
from contextlib import contextmanager
import os

# Get database URL from environment variable
DATABASE_URL = os.getenv("NEON_DATABASE_URL", "sqlite:///./test.db")

# Create engine
engine = create_engine(DATABASE_URL, echo=False)


def init_db():
    """
    Initialize the database by creating all tables.
    """
    SQLModel.metadata.create_all(engine)


@contextmanager
def get_session():
    """
    Get a database session.
    """
    with Session(engine) as session:
        yield session


def get_session_direct():
    """
    Direct function to get a database session (for FastAPI dependency injection).
    """
    session = Session(engine)
    try:
        yield session
    finally:
        session.close()