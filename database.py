"""Database configuration and SQLAlchemy session dependency."""

# Standard library support for reading environment variables.
import os

# Load database settings from a local .env file.
from dotenv import load_dotenv

# SQLAlchemy tools for creating the engine and database sessions.
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# Load environment variables before building the database URL.
load_dotenv()

# Build a PostgreSQL connection URL from environment settings.
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME")
)

# Create the SQLAlchemy engine shared by application database sessions.
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# Configure a session factory that does not automatically flush changes.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False
)


# Base class inherited by SQLAlchemy model classes.
class Base(DeclarativeBase):
    pass


# Provide a database session for FastAPI routes and close it afterward.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
