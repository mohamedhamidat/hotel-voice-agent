from uuid import uuid4

from data import HOTELS, BOOKINGS
from providers.base import HotelProvider


class MockProvider(HotelProvider):

    def __init__(self, hotel_id: str):
        if hotel_id not in HOTELS:
            raise ValueError(f"Unknown hotel: {hotel_id}")

        self.hotel = HOTELS[hotel_id]
        self.hotel_id = hotel_id

    async def get_hotel_info(self) -> dict:
        return {
            key: value
            for key, value in self.hotel.items()
            if key != "rooms"
        }

    async def search_rooms(
        self,
        check_in: str,
        check_out: str,
    ) -> list[dict]:
        return [
            room.copy()
            for room in self.hotel["rooms"]
            if room["available"] > 0
        ]

    async def get_room_rates(
        self,
        room_type: str,
    ) -> dict | None:
        for room in self.hotel["rooms"]:
            if room["type"].lower() == room_type.lower():
                return {
                    "room_type": room["type"],
                    "price_per_night": room["price"],
                    "currency": self.hotel["currency"],
                }

        return None

    async def create_booking(
        self,
        guest: dict,
        room_type: str,
        check_in: str,
        check_out: str,
    ) -> dict:
        for room in self.hotel["rooms"]:
            if room["type"].lower() == room_type.lower():

                if room["available"] <= 0:
                    raise ValueError("Room is not available")

                room["available"] -= 1

                booking_id = str(uuid4())

                booking = {
                    "booking_id": booking_id,
                    "hotel_id": self.hotel_id,
                    "guest": guest,
                    "room_type": room["type"],
                    "check_in": check_in,
                    "check_out": check_out,
                    "price_per_night": room["price"],
                    "currency": self.hotel["currency"],
                    "status": "confirmed",
                }

                BOOKINGS[booking_id] = booking

                return booking

        raise ValueError(f"Unknown room type: {room_type}")

    async def get_booking(
        self,
        booking_id: str,
    ) -> dict | None:
        booking = BOOKINGS.get(booking_id)

        if booking and booking["hotel_id"] == self.hotel_id:
            return booking

        return None