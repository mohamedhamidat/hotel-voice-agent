
import base64
import json
import logging
import textwrap
import time

from dotenv import load_dotenv

from livekit.agents import (
    Agent,
    AgentServer,
    AgentSession,
    JobContext,
    STTContextOptions,
    TurnHandlingOptions,
    cli,
    inference,
    room_io,
    mcp,
)
from livekit.plugins import ai_coustics


logger = logging.getLogger("hotel-agent")

load_dotenv(".env")


def create_tenant_token(hotel_id: str) -> str:
    """Create a dummy JWT containing the hotel tenant context."""

    header = {
        "alg": "none",
        "typ": "JWT",
    }

    payload = {
        "sub": "hotel-agent",
        "scope": f"hotel:{hotel_id}",
        "hotel_id": hotel_id,
        "iat": int(time.time()),
        "exp": int(time.time()) + 3600,
    }

    def encode(data: dict) -> str:
        raw = json.dumps(data, separators=(",", ":")).encode()
        return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()

    return f"{encode(header)}.{encode(payload)}."


class HotelAssistant(Agent):

    def __init__(self, hotel_id: str) -> None:

        instructions = f"""
        You are a professional, friendly hotel receptionist.

        You represent the hotel associated with this session.

        Help guests with hotel information, facilities, policies,
        room availability, rates and reservations.

        Always use the available hotel tools for hotel-specific information.

        Never invent hotel details, availability, prices or booking references.

        Before creating a reservation, collect the guest's name, email,
        room type, check-in date and check-out date.

        Confirm reservation details with the guest before booking.

        Only confirm a booking after the tool reports success.

        Be warm, professional and concise.
        Ask one question at a time.

        Protect guest privacy. Never reveal another guest's information.
        """

        tenant_token = create_tenant_token(hotel_id)

        super().__init__(
            llm=inference.LLM(
                model="google/gemma-4-31b-it"
            ),
            instructions=textwrap.dedent(instructions),
            tools=[
                mcp.MCPToolset(
                    id="hotel-tools",
                    mcp_server=mcp.MCPServerHTTP(
                        "http://localhost:8000/mcp",
                        transport_type="streamable_http",
                        headers={
                            "Authorization": f"Bearer {tenant_token}",
                        },
                    ),
                )
            ],
        )


server = AgentServer()


@server.rtc_session(agent_name="live-kit-agent")
async def my_agent(ctx: JobContext):

    ctx.log_context_fields = {
        "room": ctx.room.name,
    }

    # Extract hotel ID from the room name.
    hotel_id = ctx.room.name.removeprefix("hotel-")

    if not hotel_id or hotel_id == ctx.room.name:
        raise ValueError(
            f"Invalid hotel room name: {ctx.room.name}"
        )

    session = AgentSession(
        stt=inference.STT(
            model="assemblyai/assemblyai-stt-3-7-realtime-agent"
        ),
        stt_context_options=STTContextOptions(
            keyterms=["LiveKit"],
            keyterm_detection={"enabled": True},
        ),
        tts=inference.TTS(
            model="fishaudio/s3-pro",
            voice="fa4c9eb3dccc4806b382b40d61c6b10a",
        ),
        turn_handling=TurnHandlingOptions(
            turn_detection=inference.TurnDetector(version="v1"),
            preemptive_generation={"enabled": True},
        ),
        expressive=True,
    )

    await session.start(
        agent=HotelAssistant(hotel_id=hotel_id),
        room=ctx.room,
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=ai_coustics.audio_enhancement(
                    model=ai_coustics.EnhancerModel.QUAIL_VF_S
                ),
            ),
        ),
    )

    await ctx.connect()

    await session.generate_reply(
        instructions=(
            "Welcome the guest warmly and offer to help with their stay."
        )
    )


if __name__ == "__main__":
    cli.run_app(server)
