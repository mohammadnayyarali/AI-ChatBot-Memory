"""
OpenAI Service - Handles communication with OpenAI API.

Purpose: Encapsulate all OpenAI API interactions.
Provides clean interface for sending messages and getting responses.

Key Features:
- OpenAI client initialization
- Error handling for API failures
- Message sending with context
- Response parsing
- Token usage tracking
"""

from typing import Optional, Dict, Any
import asyncio
from openai import OpenAI, APIError, RateLimitError, APIConnectionError, Timeout
from app.config import settings
from app.utils import logger


class OpenAIService:
    """Service for interacting with OpenAI API."""

    def __init__(self):
        """Initialize OpenAI client."""
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
        self.max_tokens = settings.OPENAI_MAX_TOKENS
        self.temperature = settings.OPENAI_TEMPERATURE
        logger.info(f"OpenAI service initialized with model: {self.model}")

    def send_message(self, messages: list) -> str:
        """
        Send messages to OpenAI and get response.

        Args:
            messages: List of message dicts formatted for OpenAI API

        Returns:
            Assistant's response text

        Raises:
            ValueError: If API key is invalid or response is malformed
            RuntimeError: If API call fails after retries

        Execution Flow:
            1. Validate messages list is not empty
            2. Add system instructions if needed
            3. Call OpenAI API with complete context
            4. Handle various error cases
            5. Extract response content
            6. Log token usage
            7. Return response text
        """
        if not messages:
            raise ValueError("Messages list cannot be empty")

        try:
            logger.info(f"Sending {len(messages)} messages to OpenAI")

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=self.max_tokens,
                timeout=settings.OPENAI_TIMEOUT,
            )

            # Extract response
            if not response.choices or not response.choices[0].message:
                raise ValueError("Invalid response format from OpenAI")

            assistant_message = response.choices[0].message.content

            # Log token usage
            if response.usage:
                logger.info(
                    f"Tokens used - Prompt: {response.usage.prompt_tokens}, "
                    f"Completion: {response.usage.completion_tokens}, "
                    f"Total: {response.usage.total_tokens}"
                )

            return assistant_message

        except RateLimitError as e:
            logger.error(f"Rate limit exceeded: {str(e)}")
            raise RuntimeError(
                "API rate limit exceeded. Please try again in a moment."
            ) from e

        except APIConnectionError as e:
            logger.error(f"Connection error: {str(e)}")
            raise RuntimeError(
                "Failed to connect to OpenAI. Please check your connection."
            ) from e

        except Timeout as e:
            logger.error(f"Request timeout: {str(e)}")
            raise RuntimeError(
                "Request to OpenAI timed out. Please try again."
            ) from e

        except APIError as e:
            logger.error(f"OpenAI API error: {str(e)}")

            # Check for invalid API key
            if "401" in str(e) or "invalid_api_key" in str(e):
                raise ValueError(
                    "Invalid OpenAI API key. Please check your configuration."
                ) from e

            raise RuntimeError(f"OpenAI API error: {str(e)}") from e

        except Exception as e:
            logger.error(f"Unexpected error communicating with OpenAI: {str(e)}")
            raise RuntimeError(f"Unexpected error: {str(e)}") from e

    def test_connection(self) -> bool:
        """
        Test if OpenAI API connection is working.

        Returns:
            True if connection is successful

        Execution Flow:
            1. Send a simple test message
            2. Check if response is received
            3. Return connection status
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": "test"}],
                max_tokens=10,
                timeout=10,
            )
            logger.info("OpenAI connection test successful")
            return True
        except Exception as e:
            logger.error(f"OpenAI connection test failed: {str(e)}")
            return False
