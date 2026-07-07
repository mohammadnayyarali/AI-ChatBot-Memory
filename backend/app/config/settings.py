"""
Configuration Management for AI Chatbot Backend

Purpose: Centralized configuration management using Pydantic BaseSettings.
This module handles all environment variables and application settings.
"""

from pydantic_settings import BaseSettings
from pydantic import field_validator, ConfigDict
from typing import Optional
import json


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # OpenAI Configuration
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = "gpt-4o-mini"
    OPENAI_MAX_TOKENS: int = 2048
    OPENAI_TEMPERATURE: float = 0.7

    # Application Configuration
    APP_NAME: str = "AI Chatbot API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"

    # Server Configuration
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    RELOAD: bool = False

    # CORS Configuration
    CORS_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:8000",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8000",
    ]

    # Memory Configuration
    MAX_MEMORY_MESSAGES: int = 100
    MAX_CONTEXT_TOKENS: int = 4000
    TOKEN_BUFFER: int = 500

    # Timeouts
    REQUEST_TIMEOUT: int = 60
    OPENAI_TIMEOUT: int = 60

    model_config = ConfigDict(
        env_file=".env",
        case_sensitive=True,
    )

    @field_validator('OPENAI_API_KEY')
    @classmethod
    def validate_api_key(cls, v):
        """Validate OpenAI API key format."""
        if not v or not v.strip():
            raise ValueError("OPENAI_API_KEY environment variable is required")
        if not v.startswith('sk-'):
            raise ValueError(
                f"Invalid OpenAI API key format. Key must start with 'sk-', got: {v[:10]}..."
            )
        return v

    @field_validator('CORS_ORIGINS', mode='before')
    @classmethod
    def validate_cors_origins(cls, v):
        """Validate CORS origins are valid URLs."""
        if isinstance(v, str):
            try:
                v = json.loads(v)
            except json.JSONDecodeError:
                raise ValueError(f"CORS_ORIGINS must be valid JSON list, got: {v}")
        
        if not isinstance(v, list):
            raise ValueError("CORS_ORIGINS must be a list")
        
        if not v:
            raise ValueError("CORS_ORIGINS cannot be empty")
        
        for origin in v:
            if not isinstance(origin, str):
                raise ValueError(f"CORS origin must be string, got: {type(origin)}")
            if not origin.startswith(('http://', 'https://')):
                raise ValueError(f"Invalid CORS origin (must start with http/https): {origin}")
        
        return v

    @field_validator('MAX_CONTEXT_TOKENS')
    @classmethod
    def validate_context_tokens(cls, v):
        """Validate context token limit."""
        if v <= 0:
            raise ValueError("MAX_CONTEXT_TOKENS must be positive")
        if v > 32000:
            raise ValueError("MAX_CONTEXT_TOKENS exceeds OpenAI model limits (max 32000)")
        return v

    @field_validator('OPENAI_MAX_TOKENS')
    @classmethod
    def validate_max_tokens(cls, v):
        """Validate max tokens for completions."""
        if v <= 0:
            raise ValueError("OPENAI_MAX_TOKENS must be positive")
        if v > 4096:
            raise ValueError("OPENAI_MAX_TOKENS too high (max 4096 for safety)")
        return v

    @field_validator('OPENAI_TEMPERATURE')
    @classmethod
    def validate_temperature(cls, v):
        """Validate temperature is in valid range."""
        if not (0 <= v <= 2):
            raise ValueError("OPENAI_TEMPERATURE must be between 0 and 2")
        return v

    @field_validator('REQUEST_TIMEOUT', 'OPENAI_TIMEOUT')
    @classmethod
    def validate_timeouts(cls, v):
        """Validate timeout values."""
        if v <= 0:
            raise ValueError("Timeout must be positive (> 0)")
        if v > 300:
            raise ValueError("Timeout too high (max 300 seconds)")
        return v


# Create global settings instance
settings = Settings()
