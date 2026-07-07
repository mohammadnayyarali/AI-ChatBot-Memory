"""
API Routes for Chat Endpoints.

Purpose: Define all chat-related API endpoints.
Handles request validation, service orchestration, and response formatting.

Endpoints:
    POST /chat - Send a message and get AI response
    POST /reset-memory - Clear conversation history
    GET /chat-history - Retrieve full conversation history
    GET /system-status - Get system health information
"""

from fastapi import APIRouter, HTTPException, status
from typing import Dict, Any
from datetime import datetime
from app.schemas import ChatRequest, ChatResponse, ChatHistory, ResetMemoryResponse, SystemStatus, Message
from app.services import ChatService
from app.utils import logger

router = APIRouter(prefix="/api", tags=["chat"])

# Chat service instance (initialized at startup)
_chat_service: ChatService = None


def get_chat_service() -> ChatService:
    """Get chat service instance (initialized at startup)."""
    global _chat_service
    if _chat_service is None:
        raise RuntimeError(
            "Chat service not initialized. Server may not have started properly. "
            "Check logs for startup errors."
        )
    return _chat_service


def initialize_chat_service():
    """
    Initialize chat service at startup.
    
    Called from app lifespan to ensure service is ready before requests arrive.
    This prevents race conditions with lazy initialization.
    """
    global _chat_service
    _chat_service = ChatService()
    logger.info("✓ Chat service initialized at application startup")


@router.post(
    "/chat",
    response_model=ChatResponse,
    status_code=status.HTTP_200_OK,
    summary="Send a chat message",
    description="Send a message to the AI chatbot and receive a response. The message is added to memory for context.",
)
async def chat(request: ChatRequest) -> ChatResponse:
    """
    Send a message to the chatbot.

    Request:
        - message: str (1-4000 characters)

    Response:
        - user_message: The original user message
        - assistant_message: The AI's response
        - conversation_length: Total non-system messages
        - timestamp: Response generation time

    Execution Flow:
        1. Validate request with Pydantic
        2. Get chat service
        3. Process message through chat service
        4. Return formatted response
        5. Handle errors with proper HTTP status codes

    Error Handling:
        - 400: Invalid message (empty or too long)
        - 401: Invalid OpenAI API key
        - 429: Rate limit exceeded
        - 500: Server error or unexpected exception
    """
    try:
        logger.info(f"Received chat request")
        service = get_chat_service()

        # Process message
        response = service.process_message(request.message)

        logger.info(f"Chat response generated successfully")
        return response

    except ValueError as e:
        logger.warning(f"Validation error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )

    except RuntimeError as e:
        error_msg = str(e)

        # Determine status code based on error type
        if "invalid" in error_msg.lower() and "api" in error_msg.lower():
            status_code = status.HTTP_401_UNAUTHORIZED
        elif "rate limit" in error_msg.lower():
            status_code = status.HTTP_429_TOO_MANY_REQUESTS
        else:
            status_code = status.HTTP_500_INTERNAL_SERVER_ERROR

        logger.error(f"Runtime error in chat: {error_msg}")
        raise HTTPException(
            status_code=status_code,
            detail=error_msg,
        )

    except Exception as e:
        logger.error(f"Unexpected error in chat endpoint: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while processing your message.",
        )


@router.post(
    "/reset-memory",
    response_model=ResetMemoryResponse,
    status_code=status.HTTP_200_OK,
    summary="Reset conversation memory",
    description="Clear all conversation history except the system message. Allows starting a fresh conversation.",
)
async def reset_memory() -> ResetMemoryResponse:
    """
    Reset the conversation memory.

    Response:
        - success: Whether reset was successful
        - message: Status message
        - messages_cleared: Number of messages removed
        - timestamp: When reset occurred

    Execution Flow:
        1. Get chat service
        2. Call reset on chat service
        3. Log action
        4. Return reset confirmation with count
    """
    try:
        logger.info("Reset memory request received")
        service = get_chat_service()

        result = service.reset_conversation()

        logger.info(f"Memory reset successful: {result['messages_cleared']} messages cleared")

        return ResetMemoryResponse(
            success=result["success"],
            message=result["message"],
            messages_cleared=result["messages_cleared"],
            timestamp=datetime.utcnow(),
        )

    except Exception as e:
        logger.error(f"Error resetting memory: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to reset memory. Please try again.",
        )


@router.get(
    "/chat-history",
    response_model=ChatHistory,
    status_code=status.HTTP_200_OK,
    summary="Get chat history",
    description="Retrieve the complete conversation history including all messages and metadata.",
)
async def get_history() -> ChatHistory:
    """
    Get the complete chat history.

    Response:
        - messages: List of all Message objects with timestamps
        - total_messages: Total message count
        - timestamp: When history was retrieved

    Execution Flow:
        1. Get chat service
        2. Retrieve all messages
        3. Convert to Message objects with timestamps
        4. Count messages
        5. Return formatted history
    """
    try:
        logger.info("Chat history request received")
        service = get_chat_service()

        history = service.get_chat_history()

        # Convert to Message schema objects
        messages = [
            Message(
                role=msg["role"],
                content=msg["content"],
                timestamp=msg.get("timestamp"),
            )
            for msg in history["messages"]
        ]

        response = ChatHistory(
            messages=messages,
            total_messages=history["total_messages"],
            timestamp=datetime.utcnow(),
        )

        logger.info(f"Returning chat history with {len(messages)} messages")
        return response

    except Exception as e:
        logger.error(f"Error retrieving chat history: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve chat history.",
        )


@router.get(
    "/system-status",
    response_model=SystemStatus,
    status_code=status.HTTP_200_OK,
    summary="Get system status",
    description="Check the health and status of the chatbot system including OpenAI connection.",
)
async def get_system_status() -> SystemStatus:
    """
    Get system health status.

    Response:
        - status: Overall system status ('operational', 'degraded', 'error')
        - openai_connected: Whether OpenAI API is reachable
        - conversation_active: Whether conversation has messages
        - message_count: Total messages in memory
        - timestamp: When status was checked

    Execution Flow:
        1. Get chat service
        2. Check OpenAI connection
        3. Check memory status
        4. Compile status report
        5. Return status information
    """
    try:
        logger.info("System status request received")
        service = get_chat_service()

        status_info = service.get_system_status()

        response = SystemStatus(
            status=status_info["status"],
            openai_connected=status_info["openai_connected"],
            conversation_active=status_info["conversation_active"],
            message_count=status_info["message_count"],
            timestamp=datetime.utcnow(),
        )

        logger.info(f"System status: {status_info['status']}")
        return response

    except Exception as e:
        logger.error(f"Error getting system status: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve system status.",
        )
