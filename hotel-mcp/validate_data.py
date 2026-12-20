#!/usr/bin/env python3
"""Validation script for hotel data."""

import sys
import os

# Add src to path so we can import data
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from data import HOTELS, BOOKINGS

def validate_hotel_data():
    """Validate that hotel data is correctly structured."""
    print("Validating hotel data...")
    
    # Check that we have 3 hotels
    assert len(HOTELS) == 3, f"Expected 3 hotels, got {len(HOTELS)}"
    
    # Check each hotel has required fields
    expected_hotels = {"hotel_001", "hotel_002", "hotel_003"}
    actual_hotels = set(HOTELS.keys())
    assert actual_hotels == expected_hotels, f"Expected hotels {expected_hotels}, got {actual_hotels}"
    
    # Check each hotel has required structure
    for hotel_id, hotel in HOTELS.items():
        assert "id" in hotel
        assert "name" in hotel
        assert "description" in hotel
        assert "address" in hotel
        assert "currency" in hotel
        assert "check_in" in hotel
        assert "check_out" in hotel
        assert "facilities" in hotel
        assert "policies" in hotel
        assert "rooms" in hotel
        
        # Check rooms structure
        assert isinstance(hotel["rooms"], list)
        for room in hotel["rooms"]:
            assert "type" in room
            assert "price" in room
            assert "available" in room
            assert "capacity" in room
    
    # Check BOOKINGS is empty
    assert len(BOOKINGS) == 0, f"Expected BOOKINGS to be empty, got {len(BOOKINGS)} entries"
    
    print("All validations passed!")

if __name__ == "__main__":
    validate_hotel_data()