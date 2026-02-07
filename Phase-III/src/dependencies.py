from sqlmodel import Session
from fastapi import Depends
from .database import get_session_direct


def get_session():
    """
    Dependency to get database session for FastAPI endpoints.
    """
    return next(get_session_direct())


# Alternative dependency function that follows FastAPI patterns
def get_session_dep():
    """
    FastAPI dependency function for database session.
    """
    session = next(get_session_direct())
    try:
        yield session
    finally:
        session.close()


# Use this one for dependency injection
def get_db_session():
    """
    Get database session as FastAPI dependency.
    """
    session = next(get_session_direct())
    try:
        yield session
    finally:
        session.close()