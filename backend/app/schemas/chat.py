"""
Pydantic schemas for chat-related request/response models.

Purpose: Define validated data structures for API endpoints using Pydantic.
Ensures type safety and automatic validation for all incoming requests.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class Message(BaseModel):
    """Represents a single message in the conversation."""

    role: str = Field(..., description="Message role: 'user', 'assistant', or 'system'")
    content: str = Field(..., description="Message content")
    timestamp: Optional[datetime] = Field(None, description="When message was created")

    class Config:
        json_schema_extra = {
            "example": {
                "role": "user",
                "content": "What is machine learning?",
                "timestamp": "2024-01-01T12:00:00Z"
            }
        }


class ChatRequest(BaseModel):
    """Schema for incoming chat messages."""

    message: str = Field(
        ...,
        min_length=1,
        max_length=4000,
        description="User message to send to the AI"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "message": "What is artificial intelligence?"
            }
        }


class ChatResponse(BaseModel):
    """Schema for chat API responses."""

    user_message: str = Field(..., description="The user's original message")
    assistant_message: str = Field(..., description="The AI assistant's response")
    conversation_length: int = Field(..., description="Total number of messages in memory")
    timestamp: datetime = Field(..., description="When response was generated")

    class Config:
        json_schema_extra = {
            "example": {
                "user_message": "What is AI?",
                "assistant_message": "Artificial Intelligence is...",
                "conversation_length": 10,
                "timestamp": "2024-01-01T12:00:00Z"
            }
        }


class ChatHistory(BaseModel):
    """Schema for retrieving chat history."""

    messages: List[Message] = Field(..., description="List of all messages in conversation")
    total_messages: int = Field(..., description="Total count of messages")
    timestamp: datetime = Field(..., description="When history was retrieved")

    class Config:
        json_schema_extra = {
            "example": {
                "messages": [
                    {"role": "system", "content": "You are a helpful AI.", "timestamp": "2024-01-01T12:00:00Z"},
                    {"role": "user", "content": "Hello", "timestamp": "2024-01-01T12:00:01Z"},
                    {"role": "assistant", "content": "Hi there!", "timestamp": "2024-01-01T12:00:02Z"}
                ],
                "total_messages": 3,
                "timestamp": "2024-01-01T12:00:02Z"
            }
        }


class ResetMemoryResponse(BaseModel):
    """Schema for memory reset response."""

    success: bool = Field(..., description="Whether reset was successful")
    message: str = Field(..., description="Response message")
    messages_cleared: int = Field(..., description="Number of messages cleared")
    timestamp: datetime = Field(..., description="When reset occurred")

    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Memory reset successfully",
                "messages_cleared": 10,
                "timestamp": "2024-01-01T12:00:00Z"
            }
        }


class HealthCheckResponse(BaseModel):
    """Schema for health check endpoint."""

    status: str = Field(..., description="Service status")
    version: str = Field(..., description="API version")
    timestamp: datetime = Field(..., description="Health check timestamp")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "healthy",
                "version": "1.0.0",
                "timestamp": "2024-01-01T12:00:00Z"
            }
        }


class SystemStatus(BaseModel):
    """Schema for system status endpoint."""

    status: str = Field(..., description="Overall system status")
    openai_connected: bool = Field(..., description="OpenAI API connection status")
    conversation_active: bool = Field(..., description="Whether conversation is active")
    message_count: int = Field(..., description="Current conversation message count")
    timestamp: datetime = Field(..., description="Status check timestamp")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "operational",
                "openai_connected": True,
                "conversation_active": True,
                "message_count": 5,
                "timestamp": "2024-01-01T12:00:00Z"
            }
        }
