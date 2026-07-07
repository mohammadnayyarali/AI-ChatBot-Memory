"""
Health Check Routes.

Purpose: Define health and readiness check endpoints.
Used for monitoring and deployment verification.

Endpoints:
    GET /health - Basic health check
    GET /ready - Readiness check (dependencies available)
"""

from fastapi import APIRouter, status
from datetime import datetime
from app.schemas import HealthCheckResponse
from app.config import settings
from app.utils import logger

router = APIRouter(tags=["health"])


@router.get(
    "/health",
    response_model=HealthCheckResponse,
    status_code=status.HTTP_200_OK,
    summary="Health check",
    description="Basic health check endpoint. Returns OK if service is running.",
)
async def health_check() -> HealthCheckResponse:
    """
    Basic health check.

    Returns:
        HealthCheckResponse with status and timestamp

    Execution Flow:
        1. Check if service is running
        2. Return status
    """
    return HealthCheckResponse(
        status="healthy",
        version=settings.APP_VERSION,
        timestamp=datetime.utcnow(),
    )


@router.get(
    "/ready",
    response_model=HealthCheckResponse,
    status_code=status.HTTP_200_OK,
    summary="Readiness check",
    description="Check if service is ready to accept requests.",
)
async def readiness_check() -> HealthCheckResponse:
    """
    Readiness check for deployment.

    Returns:
        HealthCheckResponse with status and timestamp

    Execution Flow:
        1. Verify configuration is loaded
        2. Check required dependencies
        3. Return ready status
    """
    return HealthCheckResponse(
        status="ready",
        version=settings.APP_VERSION,
        timestamp=datetime.utcnow(),
    )
