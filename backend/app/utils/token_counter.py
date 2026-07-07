"""
Token counter utility for managing context window.

Purpose: Estimate token usage to prevent exceeding OpenAI's context limits.
Uses a simple estimation since we don't want to add tiktoken as a heavy dependency.
"""

import re
from typing import List, Dict, Any


class TokenCounter:
    """Utility for counting and managing tokens."""

    # Approximate token-to-word ratio for English
    TOKENS_PER_WORD = 1.3
    SYSTEM_MESSAGE_OVERHEAD = 4
    MESSAGE_OVERHEAD = 4

    @staticmethod
    def count_message_tokens(message: Dict[str, str]) -> int:
        """
        Estimate token count for a single message.

        Args:
            message: Message dict with 'role' and 'content'

        Returns:
            Estimated token count
        """
        content = message.get("content", "")
        role = message.get("role", "")

        # Split by whitespace to count words
        words = len(content.split())
        content_tokens = int(words * TokenCounter.TOKENS_PER_WORD)

        # Add overhead for role and formatting
        return content_tokens + TokenCounter.MESSAGE_OVERHEAD

    @staticmethod
    def count_messages_tokens(messages: List[Dict[str, str]]) -> int:
        """
        Estimate total token count for all messages.

        Args:
            messages: List of message dicts

        Returns:
            Estimated total token count
        """
        total = TokenCounter.SYSTEM_MESSAGE_OVERHEAD

        for message in messages:
            total += TokenCounter.count_message_tokens(message)

        return total

    @staticmethod
    def should_truncate_messages(
        messages: List[Dict[str, str]], max_tokens: int
    ) -> bool:
        """
        Check if messages should be truncated.

        Args:
            messages: List of messages
            max_tokens: Maximum token limit

        Returns:
            True if messages exceed limit
        """
        total_tokens = TokenCounter.count_messages_tokens(messages)
        return total_tokens > max_tokens

    @staticmethod
    def truncate_messages(
        messages: List[Dict[str, str]], max_tokens: int, keep_system: bool = True
    ) -> List[Dict[str, str]]:
        """
        Truncate messages to fit within token limit.

        Keeps the system message and most recent messages.

        Args:
            messages: List of messages to truncate
            max_tokens: Maximum token limit
            keep_system: Whether to keep system message

        Returns:
            Truncated message list
        """
        if not messages:
            return []

        # Separate system message if needed
        system_message = None
        user_messages = messages

        if keep_system and messages and messages[0]["role"] == "system":
            system_message = messages[0]
            user_messages = messages[1:]

        # Start with system message if present
        result = []
        if system_message:
            result.append(system_message)

        # Calculate available tokens
        available_tokens = (
            max_tokens
            - TokenCounter.count_message_tokens(system_message)
            if system_message
            else max_tokens
        )

        # Add messages from the end (most recent) backwards
        for message in reversed(user_messages):
            message_tokens = TokenCounter.count_message_tokens(message)
            if available_tokens - message_tokens >= 0:
                result.insert(len(result) if system_message else 0, message)
                available_tokens -= message_tokens
            else:
                break

        return result
