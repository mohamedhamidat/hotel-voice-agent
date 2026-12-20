import asyncio
from unittest.mock import AsyncMock, MagicMock
import pytest

from hotel_api.services.session import SessionService
from hotel_api.providers.base import SessionProvider


@pytest.fixture
def mock_provider():
    """Create a mock session provider"""
    return AsyncMock(spec=SessionProvider)


@pytest.fixture
def session_service(mock_provider):
    """Create a session service instance with mocked provider"""
    return SessionService(provider=mock_provider)


class TestSessionService:
    
    @pytest.mark.asyncio
    async def test_create_session(self, session_service, mock_provider):
        """Test creating a session with mocked provider"""
        # Arrange
        hotel_id = "test-hotel-123"
        expected_session_data = {
            "session_id": "test-session-456",
            "room_id": "room-789",
            "status": "active"
        }
        
        mock_provider.create_session.return_value = expected_session_data
        
        # Act
        result = await session_service.create_session(hotel_id=hotel_id)
        
        # Assert
        assert "session_id" in result
        # The service generates its own session_id, and returns the provider's data merged with it
        mock_provider.create_session.assert_called_once()
        args, kwargs = mock_provider.create_session.call_args
        
        # Verify that the provider was called with correct parameters (hotel_id and metadata)
        assert kwargs["hotel_id"] == hotel_id
        assert "session_id" in kwargs["metadata"]
        assert kwargs["metadata"]["hotel_id"] == hotel_id
        
        # Check that result contains all expected fields from provider response
        assert result["room_id"] == "room-789"
        assert result["status"] == "active"
    
    @pytest.mark.asyncio
    async def test_end_session(self, session_service, mock_provider):
        """Test ending a session with mocked provider"""
        # Arrange
        session_id = "test-session-456"
        
        # Act
        await session_service.end_session(session_id=session_id)
        
        # Assert
        mock_provider.end_session.assert_called_once_with(session_id)
    
    @pytest.mark.asyncio
    async def test_create_session_different_hotel_ids(self, session_service, mock_provider):
        """Test creating sessions with different hotel IDs"""
        # Arrange
        hotel_ids = ["hotel-1", "hotel-2", "hotel-3"]
        expected_session_data = {"session_id": "test-session", "status": "active"}
        
        mock_provider.create_session.return_value = expected_session_data
        
        # Act & Assert
        for hotel_id in hotel_ids:
            result = await session_service.create_session(hotel_id=hotel_id)
            
            # Verify provider was called with correct parameters
            mock_provider.create_session.assert_called()
            args, kwargs = mock_provider.create_session.call_args
            
            assert kwargs["hotel_id"] == hotel_id
            assert "session_id" in kwargs["metadata"]
            assert kwargs["metadata"]["hotel_id"] == hotel_id
            
            # Check that result contains all expected fields from provider response
            assert result["status"] == "active"
            
            # Reset the mock for next iteration
            mock_provider.reset_mock()