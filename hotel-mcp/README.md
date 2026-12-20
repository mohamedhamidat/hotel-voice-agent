# Hotel MCP

A Model Control Protocol (MCP) server for hotel booking operations.

## Features

This server provides tools for interacting with hotel data including:
- Get hotel information (facilities, policies, etc.)
- Search available rooms
- Get room rates
- Create reservations
- Retrieve reservations

## Running the Server

### Prerequisites
- Python 3.12+
- uv package manager

### Setup
```bash
# Install dependencies
uv sync

# Install the package in development mode
uv pip install -e .

# Run the server
hotel-mcp
```

The server will start on `http://127.0.0.1:8000`

## Available Tools

- `get_hotel_information` - Get information about a hotel
- `search_rooms` - Search available rooms for a hotel
- `get_room_rates` - Get nightly rates for a room type
- `create_reservation` - Create a hotel reservation
- `get_reservation` - Retrieve a reservation by booking reference

## Testing

```bash
# Install test dependencies
uv pip install pytest pytest-asyncio

# Run tests
pytest tests/
```

## Data Structure

The server uses mock data for three hotels:
1. Grand Hotel (hotel_001)
2. City Hotel (hotel_002) 
3. Boutique Hotel (hotel_003)

Each hotel has rooms with different types, prices, and availability.