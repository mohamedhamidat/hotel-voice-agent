from uuid import uuid4

from hotel_api.providers.base import SessionProvider


class SessionService:

    def __init__(self, provider: SessionProvider):
        self.provider = provider

    async def create_session(self, hotel_id: str) -> dict:

        session_id = str(uuid4())

        metadata = {
            "session_id": session_id,
            "hotel_id": hotel_id,
        }

        session = await self.provider.create_session(
            hotel_id=hotel_id,
            metadata=metadata,
        )

        return {
            "session_id": session_id,
            **session,
        }

    async def end_session(self, session_id: str):
        await self.provider.end_session(session_id)