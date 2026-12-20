from fastapi import FastAPI

from hotel_api.providers.livekit import LiveKitProvider
from hotel_api.services.session import SessionService

app = FastAPI(
    title="Hotel Booking API",
    version="0.1.0",
)

session_service = SessionService(
    provider=LiveKitProvider()
)


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/sessions")
async def create_session(hotel_id: str):
    return await session_service.create_session(hotel_id)


@app.delete("/sessions/{session_id}")
async def end_session(session_id: str):
    await session_service.end_session(session_id)
    return {"status": "ended"}