"""
Chat Service - Orchestrates conversation flow.

Purpose: Main service orchestrating chat, memory, and OpenAI integration.
Handles the complete flow of user message -> memory -> OpenAI -> response -> memory.

Key Features:
- Message processing
- Memory integration
- OpenAI integration
- Error handling
- Response formatting
"""

from typing import Dict, Any, Optional
from datetime import datetime
from app.services.memory_service import MemoryService
from app.services.openai_service import OpenAIService
from app.utils import logger
from app.schemas import ChatResponse


class ChatService:
    """Service for managing chat conversations."""

    def __init__(self):
        """Initialize chat service with memory and OpenAI services."""
        self.memory_service = MemoryService()
        self.openai_service = OpenAIService()
        logger.info("Chat service initialized")

    def process_message(self, user_message: str) -> ChatResponse:
        """
        Process a user message and generate AI response.

        Args:
            user_message: The user's message text

        Returns:
            ChatResponse with user message, AI response, and metadata

        Execution Flow:
            Step 1: Validate message
            Step 2: Append user message to memory
            Step 3: Get complete context from memory (with token management)
            Step 4: Send context to OpenAI
            Step 5: Receive AI response
            Step 6: Append AI response to memory
            Step 7: Format response
            Step 8: Return to user
            Step 9: Display updated history

        Error Handling:
            - Invalid message: Return validation error
            - Empty memory: System message acts as fallback
            - OpenAI API error: Raise with user-friendly message
            - Token overflow: Truncate oldest messages automatically
            - Unexpected error: Log and return error response
        """
        try:
            # Step 1: Validate
            if not user_message or not user_message.strip():
                raise ValueError("Message cannot be empty")

            logger.info(f"Processing message: {user_message[:50]}...")

            # Step 2: Append user message
            self.memory_service.add_user_message(user_message)

            # Step 3: Get context with token management
            context_messages = self.memory_service.get_openai_messages()
            logger.info(f"Sending {len(context_messages)} messages as context")

            # Step 4 & 5: Send to OpenAI and get response
            ai_response = self.openai_service.send_message(context_messages)

            if not ai_response:
                raise ValueError("Received empty response from OpenAI")

            # Step 6: Append AI response to memory
            self.memory_service.add_assistant_message(ai_response)

            # Step 7: Format response
            response = ChatResponse(
                user_message=user_message,
                assistant_message=ai_response,
                conversation_length=self.memory_service.get_conversation_length(),
                timestamp=datetime.utcnow(),
            )

            logger.info(f"Message processed successfully")

            return response

        except ValueError as e:
            logger.error(f"Validation error: {str(e)}")
            raise

        except RuntimeError as e:
            logger.error(f"Runtime error: {str(e)}")
            raise

        except Exception as e:
            logger.error(f"Unexpected error in process_message: {str(e)}")
            raise RuntimeError(f"Failed to process message: {str(e)}") from e

    def reset_conversation(self) -> Dict[str, Any]:
        """
        Reset conversation memory.

        Returns:
            Dictionary with reset information

        Execution Flow:
            1. Call memory reset
            2. Log action
            3. Return reset statistics
        """
        try:
            cleared_count = self.memory_service.reset_memory()
            logger.info(f"Conversation reset. Cleared {cleared_count} messages")

            return {
                "success": True,
                "message": "Conversation reset successfully",
                "messages_cleared": cleared_count,
                "timestamp": datetime.utcnow(),
            }

        except Exception as e:
            logger.error(f"Error resetting conversation: {str(e)}")
            raise RuntimeError(f"Failed to reset conversation: {str(e)}") from e

    def get_chat_history(self) -> Dict[str, Any]:
        """
        Get current chat history.

        Returns:
            Dictionary with message history and metadata

        Execution Flow:
            1. Get all messages from memory
            2. Convert to response format
            3. Add metadata
            4. Return to user
        """
        try:
            messages = self.memory_service.export_history()

            return {
                "messages": messages,
                "total_messages": self.memory_service.get_message_count(),
                "conversation_length": self.memory_service.get_conversation_length(),
                "timestamp": datetime.utcnow(),
            }

        except Exception as e:
            logger.error(f"Error retrieving chat history: {str(e)}")
            raise RuntimeError(f"Failed to retrieve chat history: {str(e)}") from e

    def get_memory_summary(self) -> Dict[str, Any]:
        """
        Get memory usage summary.

        Returns:
            Dictionary with memory statistics
        """
        return self.memory_service.get_memory_summary()

    def get_system_status(self) -> Dict[str, Any]:
        """
        Get system status.

        Returns:
            Dictionary with system health information

        Execution Flow:
            1. Check OpenAI connection
            2. Get memory status
            3. Compile status report
            4. Return to user
        """
        try:
            openai_connected = self.openai_service.test_connection()
            memory_summary = self.memory_service.get_memory_summary()

            return {
                "status": "operational" if openai_connected else "degraded",
                "openai_connected": openai_connected,
                "conversation_active": self.memory_service.get_conversation_length() > 0,
                "message_count": self.memory_service.get_message_count(),
                "memory_healthy": memory_summary["memory_healthy"],
                "timestamp": datetime.utcnow(),
            }

        except Exception as e:
            logger.error(f"Error getting system status: {str(e)}")
            return {
                "status": "error",
                "openai_connected": False,
                "conversation_active": False,
                "message_count": 0,
                "memory_healthy": False,
                "timestamp": datetime.utcnow(),
            }
