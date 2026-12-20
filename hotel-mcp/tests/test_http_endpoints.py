import asyncio
import json
from typing import Any

import pytest
from starlette.testclient import TestClient

from src.tools.hotel_tools import mcp


@pytest.fixture(scope="session")
def client():
    """Create a test client for the MCP server."""
    return TestClient(mcp.app)


def test_tool_endpoints(client):
    """Test that the tool endpoints are properly registered."""
    
    # Get the list of tools
    response = client.get("/mcp/tools")
    assert response.status_code == 200
    
    tools_data = response.json()
    assert "tools" in tools_data
    
    # Check that we have the expected tools
    tool_names = [tool["name"] for tool in tools_data["tools"]]
    expected_tools = [
        "get_hotel_information",
        "search_rooms", 
        "get_room_rates",
        "create_reservation",
        "get_reservation"
    ]
    
    for tool in expected_tools:
        assert tool in tool_names


def test_get_hotel_information_endpoint(client):
    """Test the get_hotel_information tool endpoint."""
    
    # Test with a valid hotel ID
    response = client.post("/mcp/tools/get_hotel_information", 
                         json={"hotel_id": "hotel_001"})
    
    assert response.status_code == 200
    result = response.json()
    
    # Verify the structure of the response
    assert "result" in result
    hotel_info = result["result"]
    
    assert hotel_info["id"] == "hotel_001"
    assert hotel_info["name"] == "Grand Hotel"
    assert "facilities" in hotel_info
    assert "policies" in hotel_info


def test_search_rooms_endpoint(client):
    """Test the search_rooms tool endpoint."""
    
    response = client.post("/mcp/tools/search_rooms",
                         json={
                             "hotel_id": "hotel_001",
                             "check_in": "2024-01-01",
                             "check_out": "2024-01-05"
                         })
    
    assert response.status_code == 200
    result = response.json()
    
    assert "result" in result
    rooms = result["result"]
    
    assert isinstance(rooms, list)
    assert len(rooms) > 0
    
    # Check that all rooms have required fields
    for room in rooms:
        assert "type" in room
        assert "price" in room
        assert "available" in room
        assert "capacity" in room


def test_get_room_rates_endpoint(client):
    """Test the get_room_rates tool endpoint."""
    
    response = client.post("/mcp/tools/get_room_rates",
                         json={
                             "hotel_id": "hotel_001",
                             "room_type": "Deluxe Double"
                         })
    
    assert response.status_code == 200
    result = response.json()
    
    assert "result" in result
    rates = result["result"]
    
    # Should return room rates information
    if rates is not None:
        assert rates["room_type"] == "Deluxe Double"
        assert rates["price_per_night"] == 250.00
        assert rates["currency"] == "GBP"


def test_create_reservation_endpoint(client):
    """Test the create_reservation tool endpoint."""
    
    guest = {
        "name": "Test Guest",
        "email": "test@example.com"
    }
    
    response = client.post("/mcp/tools/create_reservation",
                         json={
                             "hotel_id": "hotel_001",
                             "guest_name": "Test Guest",
                             "guest_email": "test@example.com",
                             "room_type": "Deluxe Double",
                             "check_in": "2024-01-01",
                             "check_out": "2024-01-05"
                         })
    
    assert response.status_code == 200
    result = response.json()
    
    assert "result" in result
    booking = result["result"]
    
    assert "booking_id" in booking
    assert booking["hotel_id"] == "hotel_001"
    assert booking["guest"]["name"] == "Test Guest"
    assert booking["room_type"] == "Deluxe Double"
    assert booking["status"] == "confirmed"


if __name__ == "__main__":
    # Run tests directly
    client = TestClient(mcp.app)
    test_tool_endpoints(client)
    test_get_hotel_information_endpoint(client)
    test_search_rooms_endpoint(client)
    test_get_room_rates_endpoint(client)
    test_create_reservation_endpoint(client)
    print("All HTTP endpoint tests passed!")