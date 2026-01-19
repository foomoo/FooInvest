"""
Database Configuration Module

This module handles the database connection and session management using SQLAlchemy.
It defines the database URL, engine, and session factory.
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Database URL for SQLite.
# 'sqlite:///./investment.db' creates the database file in the current directory.
SQLALCHEMY_DATABASE_URL = "sqlite:///./investment.db"

# Create the SQLAlchemy engine.
# check_same_thread=False is required for SQLite when using it with FastAPI's multi-threading.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Create a session factory.
# autocommit=False: We want to manually commit transactions.
# autoflush=False: We want to manually flush changes to the DB.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for our database models.
Base = declarative_base()

def get_db():
    """
    Dependency to get a database session.
    
    Yields:
        Session: A SQLAlchemy database session.
        
    Ensures the session is closed after the request is finished.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
