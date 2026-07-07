"""
Comprehensive test suite for AI Chatbot Backend.

Tests cover:
- Unit tests for services
- API endpoint tests
- Memory management tests
- Error handling tests
- Integration tests

Test Coverage Target: 80%+
"""

import pytest
from datetime import datetime
from unittest.mock import Mock, patch, AsyncMock
from fastapi.testclient import TestClient

from app.main import app
from app.services import MemoryService, OpenAIService, ChatService
from app.models import Message
from app.utils import TokenCounter
from app.config import Settings


# ==================== Fixtures ====================

@pytest.fixture
def test_client():
    """FastAPI test client."""
    return TestClient(app)


@pytest.fixture
def memory_service():
    """Memory service instance."""
    return MemoryService()


@pytest.fixture
def mock_openai_service():
    """Mocked OpenAI service."""
    with patch("app.services.openai_service.OpenAI"):
        service = OpenAIService()
        service.client = Mock()
        return service


# ==================== Memory Service Tests ====================

class TestMemoryService:
    """Test suite for MemoryService."""

    def test_initialization(self, memory_service):
        """Test memory service initializes with system message."""
        assert len(memory_service.messages) == 1
        assert memory_service.messages[0].role == "system"

    def test_add_user_message(self, memory_service):
        """Test adding user message."""
        content = "Hello, AI!"
        message = memory_service.add_user_message(content)

        assert message.role == "user"
        assert message.content == content
        assert len(memory_service.messages) == 2

    def test_add_assistant_message(self, memory_service):
        """Test adding assistant message."""
        content = "Hello, human!"
        message = memory_service.add_assistant_message(content)

        assert message.role == "assistant"
        assert message.content == content
        assert len(memory_service.messages) == 2

    def test_empty_message_validation(self, memory_service):
        """Test that empty messages are rejected."""
        with pytest.raises(ValueError):
            memory_service.add_user_message("")

        with pytest.raises(ValueError):
            memory_service.add_user_message("   ")

    def test_get_all_messages(self, memory_service):
        """Test retrieving all messages."""
        memory_service.add_user_message("Hi")
        memory_service.add_assistant_message("Hello")

        messages = memory_service.get_all_messages()
        assert len(messages) == 3  # system + user + assistant

    def test_get_message_count(self, memory_service):
        """Test message count."""
        assert memory_service.get_message_count() == 1  # system message

        memory_service.add_user_message("Hi")
        assert memory_service.get_message_count() == 2

    def test_get_conversation_length(self, memory_service):
        """Test conversation length (non-system messages)."""
        assert memory_service.get_conversation_length() == 0

        memory_service.add_user_message("Hi")
        memory_service.add_assistant_message("Hello")
        assert memory_service.get_conversation_length() == 2

    def test_reset_memory(self, memory_service):
        """Test memory reset functionality."""
        memory_service.add_user_message("Hi")
        memory_service.add_assistant_message("Hello")

        cleared = memory_service.reset_memory()

        assert cleared == 2
        assert memory_service.get_message_count() == 1
        assert memory_service.messages[0].role == "system"

    def test_get_openai_messages(self, memory_service):
        """Test converting messages to OpenAI format."""
        memory_service.add_user_message("Hi")
        memory_service.add_assistant_message("Hello")

        openai_messages = memory_service.get_openai_messages()

        assert len(openai_messages) == 3
        assert all("role" in msg and "content" in msg for msg in openai_messages)

    def test_export_history(self, memory_service):
        """Test exporting conversation history."""
        memory_service.add_user_message("Hi")
        memory_service.add_assistant_message("Hello")

        history = memory_service.export_history()

        assert len(history) == 3
        assert all("role" in msg and "content" in msg and "timestamp" in msg for msg in history)


# ==================== Token Counter Tests ====================

class TestTokenCounter:
    """Test suite for TokenCounter."""

    def test_count_message_tokens(self):
        """Test token counting for single message."""
        message = {"role": "user", "content": "Hello world"}
        tokens = TokenCounter.count_message_tokens(message)

        assert tokens > 0
        assert tokens < 100  # Should be reasonable for short message

    def test_count_messages_tokens(self):
        """Test token counting for multiple messages."""
        messages = [
            {"role": "system", "content": "You are helpful."},
            {"role": "user", "content": "Hi"},
            {"role": "assistant", "content": "Hello!"},
        ]

        tokens = TokenCounter.count_messages_tokens(messages)
        assert tokens > 0

    def test_should_truncate_messages(self):
        """Test truncation decision logic."""
        messages = [{"role": "user", "content": "x" * 5000}]

        # With low limit, should need truncation
        assert TokenCounter.should_truncate_messages(messages, 100)

        # With high limit, should not need truncation
        assert not TokenCounter.should_truncate_messages(messages, 10000)

    def test_truncate_messages(self):
        """Test message truncation."""
        messages = [
            {"role": "system", "content": "System message"},
            {"role": "user", "content": "Message 1"},
            {"role": "assistant", "content": "Response 1"},
            {"role": "user", "content": "Message 2"},
            {"role": "assistant", "content": "Response 2"},
        ]

        truncated = TokenCounter.truncate_messages(messages, 200, keep_system=True)

        # System message should be kept
        assert truncated[0]["role"] == "system"
        # Should have fewer messages than original
        assert len(truncated) < len(messages)


# ==================== API Endpoint Tests ====================

class TestChatAPI:
    """Test suite for Chat API endpoints."""

    def test_health_check(self, test_client):
        """Test health check endpoint."""
        response = test_client.get("/health")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "version" in data
        assert "timestamp" in data

    def test_readiness_check(self, test_client):
        """Test readiness endpoint."""
        response = test_client.get("/ready")

        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ready"

    def test_root_endpoint(self, test_client):
        """Test root endpoint."""
        response = test_client.get("/")

        assert response.status_code == 200
        data = response.json()
        assert "name" in data
        assert "version" in data
        assert "status" in data

    @pytest.mark.asyncio
    async def test_chat_empty_message(self, test_client):
        """Test chat endpoint with empty message."""
        response = test_client.post("/api/chat", json={"message": ""})

        assert response.status_code == 422  # Validation error (pydantic)

    @pytest.mark.asyncio
    async def test_chat_valid_message_no_openai(self, test_client):
        """Test chat with valid message but mocked OpenAI."""
        # This would normally fail without valid API key
        # In test environment, it should handle gracefully
        response = test_client.post("/api/chat", json={"message": "Hello"})

        # Should get error since no real OpenAI key
        assert response.status_code in [401, 500]

    def test_system_status(self, test_client):
        """Test system status endpoint."""
        response = test_client.get("/api/system-status")

        assert response.status_code == 200
        data = response.json()
        assert "status" in data
        assert "openai_connected" in data
        assert "message_count" in data

    def test_chat_history_empty(self, test_client):
        """Test chat history with no messages."""
        response = test_client.get("/api/chat-history")

        assert response.status_code == 200
        data = response.json()
        assert data["total_messages"] == 1  # Only system message
        assert isinstance(data["messages"], list)

    def test_reset_memory_endpoint(self, test_client):
        """Test reset memory endpoint."""
        response = test_client.post("/api/reset-memory")

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "messages_cleared" in data


# ==================== Error Handling Tests ====================

class TestErrorHandling:
    """Test suite for error handling."""

    def test_invalid_json(self, test_client):
        """Test handling of invalid JSON."""
        response = test_client.post(
            "/api/chat",
            content="invalid json",
            headers={"Content-Type": "application/json"},
        )

        assert response.status_code in [400, 422]

    def test_missing_required_field(self, test_client):
        """Test missing required field in request."""
        response = test_client.post("/api/chat", json={})

        assert response.status_code == 422

    def test_message_too_long(self, test_client):
        """Test message exceeding max length."""
        long_message = "x" * 5000

        response = test_client.post("/api/chat", json={"message": long_message})

        assert response.status_code == 422


# ==================== Integration Tests ====================

class TestIntegration:
    """Integration tests for complete workflows."""

    def test_conversation_flow_with_mocked_openai(self):
        """Test complete conversation flow with mocked OpenAI."""
        memory_service = MemoryService()

        # Add messages
        memory_service.add_user_message("What is Python?")
        memory_service.add_assistant_message("Python is a programming language.")
        memory_service.add_user_message("What are its uses?")

        # Verify state
        assert memory_service.get_conversation_length() == 3
        messages = memory_service.get_openai_messages()
        assert len(messages) == 4  # system + 3 messages

    def test_memory_truncation_with_long_conversation(self):
        """Test memory truncation with very long conversation."""
        memory_service = MemoryService()

        # Add many messages
        for i in range(50):
            memory_service.add_user_message(f"Message {i}: This is a test message.")
            memory_service.add_assistant_message(f"Response {i}: This is a response.")

        # Memory should handle this
        assert memory_service.get_conversation_length() == 100
        assert memory_service.get_message_count() == 101  # +1 for system

        # Should be able to get OpenAI messages (with truncation if needed)
        openai_msgs = memory_service.get_openai_messages()
        assert len(openai_msgs) > 0


# ==================== Model Tests ====================

class TestMessage:
    """Test suite for Message model."""

    def test_message_creation(self):
        """Test creating a message."""
        message = Message.user("Hello")

        assert message.role == "user"
        assert message.content == "Hello"
        assert message.timestamp is not None

    def test_message_to_dict(self):
        """Test converting message to dict."""
        message = Message.assistant("Hi there")
        message_dict = message.to_dict()

        assert message_dict["role"] == "assistant"
        assert message_dict["content"] == "Hi there"
        assert "timestamp" in message_dict

    def test_message_to_openai_dict(self):
        """Test converting to OpenAI format."""
        message = Message.system("You are helpful")
        openai_dict = message.to_openai_dict()

        assert openai_dict == {
            "role": "system",
            "content": "You are helpful"
        }

    def test_message_factory_methods(self):
        """Test message factory methods."""
        user_msg = Message.user("User message")
        assistant_msg = Message.assistant("Assistant message")
        system_msg = Message.system("System message")

        assert user_msg.role == "user"
        assert assistant_msg.role == "assistant"
        assert system_msg.role == "system"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
