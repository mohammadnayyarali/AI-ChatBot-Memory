"""
Main FastAPI Application Entry Point.

Purpose: Initialize and configure the FastAPI application.
Sets up middleware, routes, exception handlers, and CORS.

Application Features:
- RESTful API endpoints
- Request/response validation
- CORS configuration
- Error handling
- Health checks
- Structured logging
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZIPMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from datetime import datetime
import traceback

from app.config import settings
from app.api import chat_router, health_router
from app.api.chat import initialize_chat_service
from app.utils import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan context manager.

    Handles startup and shutdown events.

    Startup Flow:
        1. Log application start
        2. Log configuration
        3. Initialize chat service
        4. Verify OpenAI connection
        5. Yield control to application

    Shutdown Flow:
        1. Log application shutdown
        2. Clean up resources
    """
    # Startup
    logger.info("=" * 50)
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    logger.info(f"Model: {settings.OPENAI_MODEL}")
    logger.info(f"Environment: {'Development' if settings.DEBUG else 'Production'}")
    logger.info(f"CORS Origins: {settings.CORS_ORIGINS}")
    
    # Initialize chat service at startup
    initialize_chat_service()
    
    # Verify OpenAI connection
    logger.info("Testing OpenAI connection...")
    try:
        from app.api.chat import get_chat_service
        service = get_chat_service()
        is_connected = service.openai_service.test_connection()
        if is_connected:
            logger.info("✓ OpenAI connection successful")
        else:
            logger.warning("⚠ OpenAI connection test failed - check API key")
    except Exception as e:
        logger.error(f"✗ OpenAI connection error: {e}")
        logger.warning("Server starting in degraded mode - OpenAI unavailable")
    
    logger.info("=" * 50)

    yield

    # Shutdown
    logger.info("=" * 50)
    logger.info(f"Shutting down {settings.APP_NAME}")
    logger.info("=" * 50)


# Initialize FastAPI app with lifespan
app = FastAPI(
    title=settings.APP_NAME,
    description="AI Chatbot API with conversation memory",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Enable response compression for responses > 1KB
app.add_middleware(GZIPMiddleware, minimum_size=1000)


# Custom exception handlers
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Handle Pydantic validation errors.

    Returns user-friendly error message with field details.
    """
    errors = []
    for error in exc.errors():
        errors.append({
            "field": ".".join(str(x) for x in error["loc"][1:]),
            "message": error["msg"],
            "type": error["type"],
        })

    logger.warning(f"Validation error: {errors}")

    return JSONResponse(
        status_code=400,
        content={
            "detail": "Validation error",
            "errors": errors,
        },
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """
    Handle unexpected exceptions.

    Logs full traceback and returns generic error response.
    """
    logger.error(f"Unhandled exception: {str(exc)}")
    logger.error(traceback.format_exc())

    return JSONResponse(
        status_code=500,
        content={
            "detail": "Internal server error",
            "message": str(exc) if settings.DEBUG else "An error occurred",
        },
    )


# Include routers
app.include_router(health_router)
app.include_router(chat_router)


# Root endpoint
@app.get("/", tags=["root"])
async def root():
    """
    Root endpoint with API information.

    Returns:
        Dictionary with API metadata
    """
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
        "timestamp": datetime.utcnow().isoformat(),
        "docs": "/docs",
        "openapi": "/openapi.json",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.RELOAD,
        log_level=settings.LOG_LEVEL.lower(),
    )
