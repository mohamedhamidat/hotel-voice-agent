
import base64
import json
import time

from pydantic import AnyHttpUrl

from mcp.server.fastmcp import FastMCP
from mcp.server.auth.provider import AccessToken, TokenVerifier
from mcp.server.auth.settings import AuthSettings
from mcp.server.auth.middleware.auth_context import get_access_token

from providers.mock import MockProvider


class DummyTokenVerifier(TokenVerifier):

    async def verify_token(self, token: str) -> AccessToken | None:
        try:
            parts = token.split(".")

            if len(parts) != 3:
                return None

            payload_part = parts[1]
            padding = "=" * (-len(payload_part) % 4)

            payload = json.loads(
                base64.urlsafe_b64decode(
                    payload_part + padding
                )
            )

            hotel_id = payload["hotel_id"]
            scope = payload["scope"]
            subject = payload["sub"]
            expires_at = payload["exp"]

            if scope != f"hotel:{hotel_id}":
                return None

            if expires_at <= time.time():
                return None

            return AccessToken(
                token=token,
                client_id=subject,
                scopes=[scope],
                expires_at=expires_at,
                subject=subject,
                claims=payload,
            )

        except (ValueError, KeyError, TypeError, json.JSONDecodeError):
            return None


mcp = FastMCP(
    "Hotel Booking",
    token_verifier=DummyTokenVerifier(),
    auth=AuthSettings(
        issuer_url=AnyHttpUrl("http://localhost:8001"),
        resource_server_url=AnyHttpUrl("http://localhost:8000/mcp"),
        required_scopes=[],
        validate_token_resource=False,
    ),
)


def get_provider() -> MockProvider:
    token = get_access_token()

    if token is None:
        raise ValueError("Missing authentication context")

    hotel_id = token.claims.get("hotel_id")

    if not hotel_id:
        raise ValueError("Missing hotel ID in token")

    return MockProvider(hotel_id)


@mcp.tool()
async def get_hotel_information() -> dict:
    """Get information about the current hotel."""
    provider = get_provider()
    return await provider.get_hotel_info()


@mcp.tool()
async def search_rooms(
    check_in: str,
    check_out: str,
) -> list[dict]:
    """Search available rooms at the current hotel."""
    provider = get_provider()
    return await provider.search_rooms(check_in, check_out)


@mcp.tool()
async def get_room_rates(room_type: str) -> dict | None:
    """Get the nightly rate for a room type."""
    provider = get_provider()
    return await provider.get_room_rates(room_type)


@mcp.tool()
async def create_reservation(
    guest_name: str,
    guest_email: str,
    room_type: str,
    check_in: str,
    check_out: str,
) -> dict:
    """Create a reservation at the current hotel."""
    provider = get_provider()

    guest = {
        "name": guest_name,
        "email": guest_email,
    }

    return await provider.create_booking(
        guest,
        room_type,
        check_in,
        check_out,
    )


@mcp.tool()
async def get_reservation(booking_id: str) -> dict | None:
    """Retrieve a reservation at the current hotel."""
    provider = get_provider()
    return await provider.get_booking(booking_id)
