"""
Address Book API - This is the main file that starts our web application

This file creates a web server that can:
- Store addresses in a database
- Let users add, view, update, and delete addresses
- Find addresses near a specific location
"""

# Import necessary tools and libraries
import logging  # For recording what happens in our app
from contextlib import asynccontextmanager  # For modern FastAPI lifecycle management
from fastapi import FastAPI, HTTPException, Depends  # Web framework tools
from sqlalchemy.orm import Session  # Database connection tool
from typing import List  # For specifying we return multiple items
from database import get_db, init_db  # Our database setup functions
from models import Address  # Our address data structure
from schemas import AddressCreate, AddressResponse, AddressUpdate  # Data validation rules
from services import AddressService  # Our business logic functions

# Set up logging - this records what happens in our application
# Think of it like a diary that writes down important events
logging.basicConfig(
    level=logging.INFO,  # Record informational messages and above
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'  # How to format log messages
)
logger = logging.getLogger(__name__)  # Create our logger

# Modern way to handle startup events (replaces the deprecated on_event)
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager - handles startup and shutdown"""
    # Startup
    init_db()  # Create our database tables if they don't exist
    logger.info("Address Book API started successfully")
    yield
    # Shutdown (if needed)

# Create our web application
# This is like setting up a restaurant - we define what's on the menu
app = FastAPI(
    title="Address Book API",  # Name of our application
    description="A minimal API for managing addresses with coordinate-based search",  # What it does
    version="1.0.0",  # Version number
    lifespan=lifespan  # Use modern lifespan management
)

# ROOT - Welcome message when someone visits the main URL
@app.get("/")
def root():
    """Root endpoint - Shows API status and available links
    
    When someone visits http://localhost:8000, they'll see this welcome message
    with links to all the important pages.
    """
    return {
        "message": "Address Book API has started successfully!",
        "status": "running",
        "documentation": {
            "swagger_ui": "http://localhost:8000/docs",
            "redoc": "http://localhost:8000/redoc"
        },
        "endpoints": {
            "create_address": "POST http://localhost:8000/addresses/",
            "get_all_addresses": "GET http://localhost:8000/addresses/",
            "get_address_by_id": "GET http://localhost:8000/addresses/{id}",
            "update_address": "PUT http://localhost:8000/addresses/{id}",
            "delete_address": "DELETE http://localhost:8000/addresses/{id}",
            "find_nearby": "GET http://localhost:8000/addresses/nearby/?lat={lat}&lon={lon}&distance_km={distance}"
        }
    }

# CREATE - Add a new address to our address book
# This is like adding a new contact to your phone's address book
@app.post("/addresses/", response_model=AddressResponse)
def create_address(address: AddressCreate, db: Session = Depends(get_db)):
    """Create a new address with coordinates
    
    When someone sends address information to this endpoint,
    we save it to our database and return the saved address with an ID number.
    """
    logger.info(f"Creating address for: {address.street}")  # Record what we're doing
    try:
        # Try to create the address
        return AddressService.create_address(db, address)
    except Exception as e:
        # If something goes wrong, record the error and tell the user
        logger.error(f"Error creating address: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

# READ - Get all addresses from our address book
# This is like viewing all contacts in your phone
@app.get("/addresses/", response_model=List[AddressResponse])
def get_all_addresses(db: Session = Depends(get_db)):
    """Get all addresses
    
    Returns a list of all addresses stored in our database.
    """
    logger.info("Retrieving all addresses")  # Record what we're doing
    return AddressService.get_all_addresses(db)

# READ - Get one specific address by its ID number
# This is like looking up a specific contact by their name
@app.get("/addresses/{address_id}", response_model=AddressResponse)
def get_address(address_id: int, db: Session = Depends(get_db)):
    """Get address by ID
    
    Find and return one specific address using its unique ID number.
    If the address doesn't exist, we tell the user it wasn't found.
    """
    logger.info(f"Retrieving address with ID: {address_id}")  # Record what we're doing
    address = AddressService.get_address(db, address_id)
    if not address:
        # If we can't find the address, return an error
        raise HTTPException(status_code=404, detail="Address not found")
    return address

# UPDATE - Change information in an existing address
# This is like editing a contact in your phone
@app.put("/addresses/{address_id}", response_model=AddressResponse)
def update_address(address_id: int, address_update: AddressUpdate, db: Session = Depends(get_db)):
    """Update an existing address
    
    Change some or all information in an existing address.
    You only need to provide the fields you want to change.
    """
    logger.info(f"Updating address with ID: {address_id}")  # Record what we're doing
    try:
        # Try to update the address
        updated_address = AddressService.update_address(db, address_id, address_update)
        if not updated_address:
            # If the address doesn't exist, tell the user
            raise HTTPException(status_code=404, detail="Address not found")
        return updated_address
    except Exception as e:
        # If something goes wrong, record the error and tell the user
        logger.error(f"Error updating address: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))

# DELETE - Remove an address from our address book
# This is like deleting a contact from your phone
@app.delete("/addresses/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db)):
    """Delete an address
    
    Permanently remove an address from our database.
    Once deleted, it cannot be recovered.
    """
    logger.info(f"Deleting address with ID: {address_id}")  # Record what we're doing
    success = AddressService.delete_address(db, address_id)
    if not success:
        # If the address doesn't exist, tell the user
        raise HTTPException(status_code=404, detail="Address not found")
    return {"message": "Address deleted successfully"}

# SEARCH - Find addresses near a specific location
# This is like finding all restaurants within 5 miles of your current location
@app.get("/addresses/nearby/", response_model=List[AddressResponse])
def get_nearby_addresses(lat: float, lon: float, distance_km: float, db: Session = Depends(get_db)):
    """Get addresses within specified distance from given coordinates
    
    Find all addresses that are within a certain distance (in kilometers)
    from a specific latitude and longitude point.
    
    For example: Find all addresses within 10km of coordinates (40.7128, -74.0060)
    """
    logger.info(f"Searching addresses within {distance_km}km of ({lat}, {lon})")  # Record what we're doing
    return AddressService.get_nearby_addresses(db, lat, lon, distance_km)

# This runs our web server when someone runs this file directly
# It's like opening the restaurant doors to customers
if __name__ == "__main__":
    import uvicorn  # Web server software
    uvicorn.run(app, host="127.0.0.1", port=8000)  # Start server on localhost:8000