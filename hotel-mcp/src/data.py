"""Mock hotel data for the hotel MCP component."""

# Mock hotel data
HOTELS = {
    "hotel_001": {
        "id": "hotel_001",
        "name": "Grand Hotel",
        "description": "Luxury hotel located in the heart of London with panoramic city views.",
        "address": "123 Oxford Street, London, W1D 1AB",
        "currency": "GBP",
        "check_in": "14:00",
        "check_out": "11:00",
        "facilities": [
            "Swimming pool",
            "Spa & wellness center",
            "Fitness center",
            "Restaurant",
            "Bar",
            "Conference facilities",
            "Free WiFi"
        ],
        "policies": {
            "cancellation": "Free cancellation up to 24 hours before arrival",
            "pets": "Pets not allowed",
            "smoking": "Non-smoking hotel"
        },
        "rooms": [
            {
                "type": "Deluxe Double",
                "price": 250.00,
                "available": 5,
                "capacity": 2
            },
            {
                "type": "Suite",
                "price": 450.00,
                "available": 3,
                "capacity": 4
            },
            {
                "type": "Family Room",
                "price": 320.00,
                "available": 2,
                "capacity": 4
            }
        ]
    },
    "hotel_002": {
        "id": "hotel_002",
        "name": "City Hotel",
        "description": "Comfortable hotel in the bustling city center of Manchester.",
        "address": "456 Market Street, Manchester, M1 1CD",
        "currency": "GBP",
        "check_in": "14:30",
        "check_out": "10:30",
        "facilities": [
            "Free WiFi",
            "24-hour front desk",
            "Business center",
            "Parking (self-park)",
            "Restaurant"
        ],
        "policies": {
            "cancellation": "Free cancellation up to 48 hours before arrival",
            "pets": "Pets not allowed",
            "smoking": "Designated smoking areas available"
        },
        "rooms": [
            {
                "type": "Standard Double",
                "price": 120.00,
                "available": 8,
                "capacity": 2
            },
            {
                "type": "Executive Room",
                "price": 180.00,
                "available": 4,
                "capacity": 2
            },
            {
                "type": "Family Suite",
                "price": 280.00,
                "available": 2,
                "capacity": 4
            }
        ]
    },
    "hotel_003": {
        "id": "hotel_003",
        "name": "Boutique Hotel",
        "description": "Charming boutique hotel in the historic heart of Edinburgh with unique architectural features.",
        "address": "789 Royal Mile, Edinburgh, EH1 1EF",
        "currency": "GBP",
        "check_in": "15:00",
        "check_out": "11:00",
        "facilities": [
            "Free WiFi",
            "Spa & sauna",
            "Restaurant with local cuisine",
            "Boutique shop",
            "Garden terrace",
            "Concierge service"
        ],
        "policies": {
            "cancellation": "Free cancellation up to 72 hours before arrival",
            "pets": "Small pets allowed with prior approval",
            "smoking": "Non-smoking hotel"
        },
        "rooms": [
            {
                "type": "Classic Double",
                "price": 190.00,
                "available": 6,
                "capacity": 2
            },
            {
                "type": "Premium Suite",
                "price": 320.00,
                "available": 3,
                "capacity": 4
            },
            {
                "type": "Deluxe Room",
                "price": 240.00,
                "available": 2,
                "capacity": 3
            }
        ]
    }
}

# Empty bookings dictionary to hold reservations created during runtime
BOOKINGS = {}