from livekit import api
import json

from hotel_api.config import (
    LIVEKIT_URL,
    LIVEKIT_API_KEY,
    LIVEKIT_API_SECRET,
)
from hotel_api.providers.base import SessionProvider


class LiveKitProvider(SessionProvider):

    async def create_session(
        self,
        hotel_id: str,
        metadata: dict,
    ) -> dict:

        room_name = f"hotel-{hotel_id}"

        lkapi = api.LiveKitAPI(
            url=LIVEKIT_URL,
            api_key=LIVEKIT_API_KEY,
            api_secret=LIVEKIT_API_SECRET,
        )

        try:
            await lkapi.room.create_room(
                api.CreateRoomRequest(name=room_name)
            )

            await lkapi.agent_dispatch.create_dispatch(
                api.CreateAgentDispatchRequest(
                    agent_name="live-kit-agent",
                    room=room_name,
                    metadata=json.dumps(metadata),
                )
            )

            token = (
                api.AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
                .with_identity(f"guest-{hotel_id}")
                .with_name("Guest")
                .with_grants(
                    api.VideoGrants(
                        room_join=True,
                        room=room_name,
                    )
                )
            )

            return {
                "session_id": room_name,
                "room_name": room_name,
                "url": LIVEKIT_URL,
                "token": token.to_jwt(),
                "metadata": metadata,
            }

        finally:
            await lkapi.aclose()

    async def end_session(self, session_id: str) -> None:

        lkapi = api.LiveKitAPI(
            url=LIVEKIT_URL,
            api_key=LIVEKIT_API_KEY,
            api_secret=LIVEKIT_API_SECRET,
        )

        try:
            await lkapi.room.delete_room(
                api.DeleteRoomRequest(room=session_id)
            )
        finally:
            await lkapi.aclose()