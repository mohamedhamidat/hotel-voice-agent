from abc import ABC, abstractmethod
from typing import Any


class SessionProvider(ABC):

    @abstractmethod
    async def create_session(
        self,
        hotel_id: str,
        metadata: dict[str, Any],
    ) -> dict[str, Any]:
        ...

    @abstractmethod
    async def end_session(
        self,
        session_id: str,
    ) -> None:
        ...