"""
Message models for internal representation.

Purpose: Define internal message structure used by services.
Different from schemas - models are for internal use, schemas are for API validation.
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import Optional, Dict, Any


@dataclass
class Message:
    """
    Internal representation of a message.
    
    Attributes:
        role: Message role (system, user, assistant)
        content: Message content/text
        timestamp: When message was created
        metadata: Optional additional metadata
    """

    role: str
    content: str
    timestamp: Optional[datetime] = None
    metadata: Optional[Dict[str, Any]] = None

    def __post_init__(self):
        """Initialize timestamp if not provided."""
        if self.timestamp is None:
            self.timestamp = datetime.utcnow()

    def to_dict(self) -> Dict[str, Any]:
        """Convert message to dictionary."""
        return {
            "role": self.role,
            "content": self.content,
            "timestamp": self.timestamp.isoformat() if self.timestamp else None,
        }

    def to_openai_dict(self) -> Dict[str, str]:
        """Convert to OpenAI API format."""
        return {
            "role": self.role,
            "content": self.content,
        }

    @staticmethod
    def system(content: str) -> "Message":
        """Create a system message."""
        return Message(role="system", content=content)

    @staticmethod
    def user(content: str) -> "Message":
        """Create a user message."""
        return Message(role="user", content=content)

    @staticmethod
    def assistant(content: str) -> "Message":
        """Create an assistant message."""
        return Message(role="assistant", content=content)
