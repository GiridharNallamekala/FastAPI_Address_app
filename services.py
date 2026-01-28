"""
Business Logic - This file contains the actual work our application does

Think of this as the staff in our address book office who know how to:
- Add new addresses to the filing system
- Find and retrieve addresses
- Update existing addresses
- Delete addresses
- Calculate distances between locations
"""

# Import the tools we need
import logging  # For recording what happens
from sqlalchemy.orm import Session  # Database connection
from geopy.distance import geodesic  # Tool for calculating distances on Earth
from typing import List, Optional  # For specifying data types
from models import Address  # Our address data structure
from schemas import AddressCreate, AddressUpdate  # Validation rules

# Set up logging for this file
logger = logging.getLogger(__name__)

class AddressService:
    """Address Service - The main worker class for address operations
    
    This class contains all the functions that actually do the work
    with addresses in our database.
    """
    
    @staticmethod
    def create_address(db: Session, address_data: AddressCreate) -> Address:
        """Create a new address in the database
        
        Takes the address information provided by the user,
        saves it to the database, and returns the saved address with its new ID.
        """
        # Convert the address data into a database object
        db_address = Address(**address_data.dict())
        
        # Add it to the database
        db.add(db_address)  # Stage the address for saving
        db.commit()  # Actually save it to the database
        db.refresh(db_address)  # Get the updated version with the new ID
        
        # Record what we did
        logger.info(f"Created address with ID: {db_address.id}")
        return db_address
    
    @staticmethod
    def get_address(db: Session, address_id: int) -> Optional[Address]:
        """Find one specific address by its ID number
        
        Searches the database for an address with the given ID.
        Returns the address if found, or None if it doesn't exist.
        """
        return db.query(Address).filter(Address.id == address_id).first()
    
    @staticmethod
    def get_all_addresses(db: Session) -> List[Address]:
        """Get all addresses from the database
        
        Returns a list containing every address stored in our database.
        """
        return db.query(Address).all()
    
    @staticmethod
    def update_address(db: Session, address_id: int, address_update: AddressUpdate) -> Optional[Address]:
        """Update an existing address with new information
        
        Finds the address by ID, updates only the fields that were provided,
        and saves the changes to the database.
        """
        # First, find the address we want to update
        db_address = db.query(Address).filter(Address.id == address_id).first()
        if not db_address:
            return None  # Address doesn't exist
        
        # Get only the fields that were provided (not None)
        update_data = address_update.dict(exclude_unset=True)
        
        # Update each provided field
        for field, value in update_data.items():
            setattr(db_address, field, value)  # Set the new value
        
        # Save the changes
        db.commit()  # Save to database
        db.refresh(db_address)  # Get the updated version
        
        # Record what we did
        logger.info(f"Updated address with ID: {address_id}")
        return db_address
    
    @staticmethod
    def delete_address(db: Session, address_id: int) -> bool:
        """Delete an address from the database
        
        Finds the address by ID and permanently removes it from the database.
        Returns True if successful, False if the address wasn't found.
        """
        # Find the address we want to delete
        db_address = db.query(Address).filter(Address.id == address_id).first()
        if not db_address:
            return False  # Address doesn't exist
        
        # Delete it from the database
        db.delete(db_address)  # Mark for deletion
        db.commit()  # Actually remove it
        
        # Record what we did
        logger.info(f"Deleted address with ID: {address_id}")
        return True
    
    @staticmethod
    def get_nearby_addresses(db: Session, lat: float, lon: float, distance_km: float) -> List[Address]:
        """Find addresses within a certain distance from a point
        
        This function:
        1. Gets all addresses from the database
        2. Calculates the distance from each address to the given point
        3. Returns only addresses that are within the specified distance
        
        Think of it like drawing a circle on a map and finding all addresses inside that circle.
        """
        # Get all addresses from the database
        all_addresses = db.query(Address).all()
        nearby_addresses = []  # List to store addresses we find
        
        # The reference point (center of our search circle)
        reference_point = (lat, lon)
        
        # Check each address to see if it's close enough
        for address in all_addresses:
            # Get the address's location
            address_point = (address.latitude, address.longitude)
            
            # Calculate the distance between the reference point and this address
            # geodesic gives us the actual distance following Earth's curve
            distance = geodesic(reference_point, address_point).kilometers
            
            # If the address is within our search distance, add it to our results
            if distance <= distance_km:
                nearby_addresses.append(address)
        
        # Record what we found
        logger.info(f"Found {len(nearby_addresses)} addresses within {distance_km}km")
        return nearby_addresses