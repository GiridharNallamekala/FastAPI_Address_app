"""
Database Setup - This file handles our data storage

Think of this as setting up a filing cabinet where we store all our addresses.
We use SQLite, which is like a simple digital filing cabinet that stores data in a file.
"""

# Import the tools we need to work with databases
from sqlalchemy import create_engine  # Creates connection to database
from sqlalchemy.ext.declarative import declarative_base  # Base class for our data models
from sqlalchemy.orm import sessionmaker  # Manages database sessions

# Tell our app where to store the data
# This creates a file called 'addresses.db' in our project folder
DATABASE_URL = "sqlite:///./addresses.db"

# Create the database engine - this is like the key to our filing cabinet
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Create a session factory - this manages our conversations with the database
# Think of it as a way to check out files from the filing cabinet
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create a base class that all our data models will inherit from
# This is like defining the basic structure of our filing system
Base = declarative_base()

def get_db():
    """Get a database connection
    
    This function gives us access to the database.
    It's like checking out the filing cabinet key, using it, then returning it.
    """
    db = SessionLocal()  # Get a database session
    try:
        yield db  # Give the session to whoever needs it
    finally:
        db.close()  # Always close the session when done

def init_db():
    """Initialize database tables
    
    This creates all the tables (filing drawers) we need in our database.
    If they already exist, it does nothing.
    """
    Base.metadata.create_all(bind=engine)