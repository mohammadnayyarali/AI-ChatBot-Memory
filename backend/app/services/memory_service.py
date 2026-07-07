"""
Memory Service - Manages conversation history and context.

Purpose: Central service for managing all conversation memory.
Handles message storage, retrieval, memory reset, and token management.

Key Features:
- Append user and AI messages to memory
- Send complete context to OpenAI
- Token-aware context management
- Memory reset capability
- Message history retrieval
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
from app.models import Message
from app.config import settings
from app.utils import logger, TokenCounter


class MemoryService:
    """Service for managing conversation memory and history."""

    def __init__(self):
        """Initialize memory service with system message."""
        self.messages: List[Message] = []
        self._initialize_system_message()

    def _initialize_system_message(self) -> None:
        """Initialize with system message."""
        system_message = Message.system(
            "You are a helpful, intelligent, and friendly AI assistant. "
            "You provide accurate information, thoughtful responses, and helpful guidance. "
            "You maintain context throughout the conversation and refer back to previous messages when relevant. "
            "Always be clear, concise, and professional in your responses."
        )
        self.messages.append(system_message)
        logger.info("Memory service initialized with system message")

    def add_user_message(self, content: str) -> Message:
        """
        Add a user message to memory.

        Args:
            content: User message content

        Returns:
            The added Message object

        Execution Flow:
            1. Validate message content (non-empty)
            2. Create Message object with timestamp
            3. Append to messages list
            4. Log the addition
            5. Return message
        """
        if not content or not content.strip():
            raise ValueError("User message cannot be empty")

        message = Message.user(content.strip())
        self.messages.append(message)
        logger.info(f"Added user message. Memory size: {len(self.messages)}")
        return message

    def add_assistant_message(self, content: str) -> Message:
        """
        Add an assistant message to memory.

        Args:
            content: Assistant message content

        Returns:
            The added Message object

        Execution Flow:
            1. Validate message content
            2. Create Message object with timestamp
            3. Append to messages list
            4. Log the addition
            5. Return message
        """
        if not content or not content.strip():
            raise ValueError("Assistant message cannot be empty")

        message = Message.assistant(content.strip())
        self.messages.append(message)
        logger.info(f"Added assistant message. Memory size: {len(self.messages)}")
        return message

    def get_all_messages(self) -> List[Message]:
        """
        Get all messages in memory.

        Returns:
            List of all Message objects
        """
        return self.messages.copy()

    def get_openai_messages(self) -> List[Dict[str, str]]:
        """
        Get messages formatted for OpenAI API.

        Returns:
            List of messages in OpenAI format: [{"role": "...", "content": "..."}]

        Execution Flow:
            1. Check if token limit exceeded
            2. Truncate if necessary (keep system + recent messages)
            3. Convert each message to OpenAI format
            4. Log the context being sent
            5. Return formatted messages
        """
        # Check token count
        openai_format = [msg.to_openai_dict() for msg in self.messages]
        token_count = TokenCounter.count_messages_tokens(openai_format)

        logger.info(f"Context tokens: {token_count}/{settings.MAX_CONTEXT_TOKENS}")

        # Truncate if necessary
        if token_count > settings.MAX_CONTEXT_TOKENS:
            logger.warning(f"Truncating messages to fit token limit")
            openai_format = TokenCounter.truncate_messages(
                openai_format, settings.MAX_CONTEXT_TOKENS
            )

        return openai_format

    def get_message_count(self) -> int:
        """
        Get total number of messages in memory.

        Returns:
            Count of messages
        """
        return len(self.messages)

    def get_conversation_length(self) -> int:
        """
        Get conversation length (excluding system message).

        Returns:
            Count of non-system messages
        """
        return len([m for m in self.messages if m.role != "system"])

    def reset_memory(self) -> int:
        """
        Reset memory to only system message.

        Returns:
            Number of messages cleared

        Execution Flow:
            1. Count messages before reset
            2. Save system message if it exists
            3. Clear all messages
            4. Re-add system message
            5. Log reset action
            6. Return count of cleared messages
        """
        cleared_count = len(self.messages) - 1  # Don't count system message

        if cleared_count > 0:
            # Keep system message
            system_msg = self.messages[0] if self.messages else None
            self.messages.clear()

            if system_msg:
                self.messages.append(system_msg)
            else:
                self._initialize_system_message()

            logger.info(f"Memory reset. Cleared {cleared_count} messages")

        return cleared_count

    def get_memory_summary(self) -> Dict[str, Any]:
        """
        Get summary of current memory state.

        Returns:
            Dictionary with memory statistics
        """
        openai_msgs = self.get_openai_messages()
        token_count = TokenCounter.count_messages_tokens(openai_msgs)

        return {
            "total_messages": self.get_message_count(),
            "conversation_length": self.get_conversation_length(),
            "estimated_tokens": token_count,
            "token_limit": settings.MAX_CONTEXT_TOKENS,
            "memory_healthy": token_count < settings.MAX_CONTEXT_TOKENS,
        }

    def export_history(self) -> List[Dict[str, Any]]:
        """
        Export conversation history as dictionaries.

        Returns:
            List of message dictionaries with all fields
        """
        return [msg.to_dict() for msg in self.messages]
