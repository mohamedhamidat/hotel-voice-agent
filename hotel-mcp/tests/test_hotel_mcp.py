import asyncio
import json
from typing import Any
from unittest.mock import patch

import pytest
from starlette.testclient import TestClient

from src.server import main


@pytest.fixture(scope="session")
def client():
    """Create a test client for the MCP server."""
    # We need to create a proper test setup with mock data
    from src.tools.hotel_tools import mcp
    from src.data import HOTELS, BOOKINGS
    
    # Create a new test client without starting the full server
    return TestClient(mcp.app)


@pytest.mark.asyncio
async def test_get_hotel_information():
    """Test getting hotel information."""
    from src.tools.hotel_tools import mcp
    from src.providers.mock import MockProvider
    
    # Test with Grand Hotel
    provider = MockProvider("hotel_001")
    result = await provider.get_hotel_info()
    
    assert result["id"] == "hotel_001"
    assert result["name"] == "Grand Hotel"
    assert "facilities" in result
    assert "policies" in result
    assert "rooms" not in result  # rooms should be excluded


@pytest.mark.asyncio
async def test_search_rooms():
    """Test searching for available rooms."""
    from src.tools.hotel_tools import mcp
    from src.providers.mock import MockProvider
    
    provider = MockProvider("hotel_001")
    result = await provider.search_rooms("2024-01-01", "2024-01-05")
    
    assert isinstance(result, list)
    assert len(result) > 0
    for room in result:
        assert "type" in room
        assert "price" in room
        assert "available" in room
        assert "capacity" in room
        assert room["available"] > 0


@pytest.mark.asyncio
async def test_get_room_rates():
    """Test getting room rates."""
    from src.tools.hotel_tools import mcp
    from src.providers.mock import MockProvider
    
    provider = MockProvider("hotel_001")
    
    # Test with existing room type
    result = await provider.get_room_rates("Deluxe Double")
    assert result is not None
    assert result["room_type"] == "Deluxe Double"
    assert result["price_per_night"] == 250.00
    assert result["currency"] == "GBP"
    
    # Test with non-existing room type
    result = await provider.get_room_rates("NonExistent Room")
    assert result is None


@pytest.mark.asyncio
async def test_create_reservation():
    """Test creating a reservation."""
    from src.tools.hotel_tools import mcp
    from src.providers.mock import MockProvider
    
    provider = MockProvider("hotel_001")
    
    guest = {
        "name": "John Doe",
        "email": "john@example.com"
    }
    
    result = await provider.create_booking(
        guest,
        "Deluxe Double",
        "2024-01-01",
        "2024-01-05"
    )
    
    assert result is not None
    assert "booking_id" in result
    assert result["hotel_id"] == "hotel_001"
    assert result["guest"]["name"] == "John Doe"
    assert result["room_type"] == "Deluxe Double"
    assert result["status"] == "confirmed"


@pytest.mark.asyncio
async def test_get_reservation():
    """Test retrieving a reservation."""
    from src.tools.hotel_tools import mcp
    from src.providers.mock import MockProvider
    
    # First create a booking
    provider = MockProvider("hotel_001")
    
    guest = {
        "name": "Jane Smith",
        "email": "jane@example.com"
    }
    
    booking = await provider.create_booking(
        guest,
        "Suite",
        "2024-01-01",
        "2024-01-05"
    )
    
    # Now retrieve it
    result = await provider.get_booking(booking["booking_id"])
    
    assert result is not None
    assert result["booking_id"] == booking["booking_id"]
    assert result["guest"]["name"] == "Jane Smith"


def test_server_startup():
    """Test that the server can be initialized."""
    # This tests that our imports work correctly
    from src.server import main
    from src.tools.hotel_tools import mcp
    
    # Just ensure it doesn't crash on import
    assert mcp is not None


if __name__ == "__main__":
    # Run the tests directly if needed
    asyncio.run(test_get_hotel_information())
    asyncio.run(test_search_rooms())
    asyncio.run(test_get_room_rates())
    asyncio.run(test_create_reservation())
    asyncio.run(test_get_reservation())
    print("All tests passed!")