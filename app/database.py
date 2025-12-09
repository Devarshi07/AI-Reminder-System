# app/database.py
import os
from sqlmodel import SQLModel, Session, create_engine
from dotenv import load_dotenv

load_dotenv()

# Get DB URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/reminder_db")

engine = create_engine(DATABASE_URL)

def create_db_and_tables():
    """Creates tables. NOTE: Models must be imported before running this."""
    SQLModel.metadata.create_all(engine)

def get_session():
    """Dependency generator for FastAPI."""
    with Session(engine) as session:
        yield session