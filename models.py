"""
Data Models - This defines what an address looks like in our database

Think of this as designing a form that everyone must fill out when adding an address.
We specify exactly what information we need and what type each piece should be.
"""

# Import the tools we need to define our data structure
from sqlalchemy import Column, Integer, String, Float  # Different types of data fields
from database import Base  # Our base class for database models

class Address(Base):
    """Address Model - This defines the structure of an address in our database
    
    Think of this as a template for an address card that contains:
    - A unique ID number (like a serial number)
    - Street address
    - City name
    - State or province
    - Postal/ZIP code
    - Country name
    - Latitude (north-south position on Earth)
    - Longitude (east-west position on Earth)
    """
    
    # Tell the database what to call our table
    __tablename__ = "addresses"
    
    # Define each field in our address
    id = Column(Integer, primary_key=True, index=True)  # Unique ID number, automatically assigned
    street = Column(String, nullable=False)  # Street address (required)
    city = Column(String, nullable=False)  # City name (required)
    state = Column(String, nullable=False)  # State/province (required)
    zip_code = Column(String, nullable=False)  # Postal code (required)
    country = Column(String, nullable=False)  # Country name (required)
    latitude = Column(Float, nullable=False)  # North-south coordinate (required)
    longitude = Column(Float, nullable=False)  # East-west coordinate (required)