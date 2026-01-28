# Address Book API

A minimal FastAPI application for managing addresses with coordinate-based search functionality.

## Features

- **CRUD Operations**: Create, read, update, and delete addresses
- **Coordinate Storage**: Each address includes latitude and longitude coordinates
- **Distance-based Search**: Find addresses within a specified distance from given coordinates
- **SQLite Database**: Persistent storage using SQLite
- **Input Validation**: Comprehensive validation for all address fields
- **Logging**: Structured logging throughout the application
- **API Documentation**: Built-in Swagger UI documentation

## Project Structure

```
GiriProject/
├── main.py           # FastAPI application entry point
├── database.py       # Database configuration and connection
├── models.py         # SQLAlchemy models
├── schemas.py        # Pydantic schemas for validation
├── services.py       # Business logic and services
├── requirements.txt  # Python dependencies
└── README.md        # This file
```

## Installation and Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd c:\Users\9901201\OneDrive - AutomatonsX\Desktop\GiriProject
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8002
   ```

## Usage

### Access the API

- **API Base URL**: http://localhost:8002
- **Interactive Documentation**: http://localhost:8002/docs
- **Alternative Documentation**: http://localhost:8002/redoc

### API Endpoints

#### Create Address
- **POST** `/addresses/`
- **Body**: JSON with address details including coordinates
```json
{
  "street": "123 Main St",
  "city": "New York",
  "state": "NY",
  "zip_code": "10001",
  "country": "USA",
  "latitude": 40.7128,
  "longitude": -74.0060
}
```

#### Get All Addresses
- **GET** `/addresses/`

#### Get Address by ID
- **GET** `/addresses/{address_id}`

#### Update Address
- **PUT** `/addresses/{address_id}`
- **Body**: JSON with fields to update (partial updates supported)

#### Delete Address
- **DELETE** `/addresses/{address_id}`

#### Find Nearby Addresses
- **GET** `/addresses/nearby/?lat={latitude}&lon={longitude}&distance_km={distance}`
- **Parameters**:
  - `lat`: Latitude of reference point
  - `lon`: Longitude of reference point
  - `distance_km`: Search radius in kilometers

### Example Usage

1. **Create an address**:
   ```bash
   curl -X POST "http://localhost:8002/addresses/" \
   -H "Content-Type: application/json" \
   -d '{
     "street": "Times Square",
     "city": "New York",
     "state": "NY",
     "zip_code": "10036",
     "country": "USA",
     "latitude": 40.7580,
     "longitude": -73.9855
   }'
   ```

2. **Find nearby addresses**:
   ```bash
   curl "http://localhost:8002/addresses/nearby/?lat=40.7580&lon=-73.9855&distance_km=5"
   ```

## Technical Details

### Dependencies
- **FastAPI**: Modern web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **Uvicorn**: ASGI server for running the application
- **Geopy**: Library for calculating geographical distances

### Validation
- Latitude: Must be between -90 and 90
- Longitude: Must be between -180 and 180
- All text fields: Cannot be empty or whitespace-only
- Coordinates: Required for distance calculations

### Distance Calculation
Uses the geodesic distance calculation from the `geopy` library, which provides accurate distance measurements between coordinates on Earth's surface.

### Database
- SQLite database file (`addresses.db`) is created automatically
- Database tables are initialized on application startup
- No manual database setup required

### Logging
- Structured logging with timestamps
- Logs all CRUD operations
- Error logging for debugging
- Info-level logging for operational insights

## Development

To run in development mode with auto-reload:
```bash
uvicorn main:app --reload
```

The application will automatically restart when code changes are detected.

## Production Deployment

For production deployment, consider:
- Using a production ASGI server like Gunicorn with Uvicorn workers
- Configuring environment-specific database connections
- Setting up proper logging configuration
- Implementing authentication and authorization if needed
- Adding rate limiting and other security measures