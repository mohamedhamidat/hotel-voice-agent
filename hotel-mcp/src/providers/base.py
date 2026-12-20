from abc import ABC, abstractmethod
from typing import Any


class HotelProvider(ABC):

    @abstractmethod
    async def get_hotel_info(self) -> dict[str, Any]:
        ...

    @abstractmethod
    async def search_rooms(
        self,
        check_in: str,
        check_out: str,
    ) -> list[dict[str, Any]]:
        ...

    @abstractmethod
    async def get_room_rates(
        self,
        room_type: str,
    ) -> dict[str, Any] | None:
        ...

    @abstractmethod
    async def create_booking(
        self,
        guest: dict[str, Any],
        room_type: str,
        check_in: str,
        check_out: str,
    ) -> dict[str, Any]:
        ...

    @abstractmethod
    async def get_booking(
        self,
        booking_id: str,
    ) -> dict[str, Any] | None:
        ...