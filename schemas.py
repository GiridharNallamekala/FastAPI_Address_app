"""
Data Validation Rules - This file defines the rules for valid address data

Think of this as a quality control inspector that checks if the information
someone provides meets our standards before we save it to the database.
"""

# Import validation tools
from pydantic import BaseModel, validator  # Tools for data validation
from typing import Optional  # For fields that might be empty

class AddressBase(BaseModel):
    """Base Address Schema - The basic rules all addresses must follow
    
    This defines what a complete address should contain and validates that:
    - All text fields have actual content (not empty)
    - Latitude is between -90 and 90 (valid Earth coordinates)
    - Longitude is between -180 and 180 (valid Earth coordinates)
    """
    
    # Define what fields an address must have
    street: str      # Street address (text)
    city: str        # City name (text)
    state: str       # State/province (text)
    zip_code: str    # Postal code (text)
    country: str     # Country name (text)
    latitude: float  # North-south coordinate (decimal number)
    longitude: float # East-west coordinate (decimal number)
    
    @validator('latitude')
    def validate_latitude(cls, v):
        """Check if latitude is valid
        
        Latitude must be between -90 (South Pole) and 90 (North Pole)
        """
        if not -90 <= v <= 90:
            raise ValueError('Latitude must be between -90 and 90')
        return v
    
    @validator('longitude')
    def validate_longitude(cls, v):
        """Check if longitude is valid
        
        Longitude must be between -180 and 180 (around the Earth)
        """
        if not -180 <= v <= 180:
            raise ValueError('Longitude must be between -180 and 180')
        return v
    
    @validator('street', 'city', 'state', 'zip_code', 'country')
    def validate_not_empty(cls, v):
        """Check that text fields are not empty
        
        All address fields must contain actual text, not just spaces
        """
        if not v or not v.strip():  # If empty or only whitespace
            raise ValueError('Field cannot be empty')
        return v.strip()  # Remove extra spaces from beginning and end

class AddressCreate(AddressBase):
    """Schema for Creating New Addresses
    
    When someone wants to add a new address, they must provide
    all the information defined in AddressBase.
    """
    pass  # Uses all the same rules as AddressBase

class AddressUpdate(BaseModel):
    """Schema for Updating Existing Addresses
    
    When someone wants to change an existing address, they can provide
    only the fields they want to update. All fields are optional.
    """
    
    # All fields are optional (might be None if not provided)
    street: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    zip_code: Optional[str] = None
    country: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    
    @validator('latitude')
    def validate_latitude(cls, v):
        """Check latitude only if it's provided"""
        if v is not None and not -90 <= v <= 90:
            raise ValueError('Latitude must be between -90 and 90')
        return v
    
    @validator('longitude')
    def validate_longitude(cls, v):
        """Check longitude only if it's provided"""
        if v is not None and not -180 <= v <= 180:
            raise ValueError('Longitude must be between -180 and 180')
        return v

class AddressResponse(AddressBase):
    """Schema for Returning Address Data
    
    When we send address information back to the user,
    we include all the address details plus the unique ID number.
    """
    
    id: int  # The unique ID number assigned by our database
    
    class Config:
        """Configuration for this schema
        
        This tells the system how to convert database objects
        into the format we send back to users.
        """
        from_attributes = True  # Allow conversion from database objects