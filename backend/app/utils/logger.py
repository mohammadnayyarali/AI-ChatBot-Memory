"""
Logging utility module.

Purpose: Configure structured logging for the application.
Provides consistent logging across all modules.
"""

import logging
import sys
from typing import Optional
from app.config import settings


class LogFormatter(logging.Formatter):
    """Custom formatter for structured logging."""

    FORMATS = {
        logging.DEBUG: "%(asctime)s - %(name)s - DEBUG - %(message)s",
        logging.INFO: "%(asctime)s - %(name)s - INFO - %(message)s",
        logging.WARNING: "%(asctime)s - %(name)s - WARNING - %(message)s",
        logging.ERROR: "%(asctime)s - %(name)s - ERROR - %(message)s",
        logging.CRITICAL: "%(asctime)s - %(name)s - CRITICAL - %(message)s",
    }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt, datefmt="%Y-%m-%d %H:%M:%S")
        return formatter.format(record)


def get_logger(name: str, level: Optional[str] = None) -> logging.Logger:
    """
    Get a configured logger instance.

    Args:
        name: Logger name (usually __name__)
        level: Log level (uses settings.LOG_LEVEL if not provided)

    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    # Set log level
    log_level = level or settings.LOG_LEVEL
    logger.setLevel(getattr(logging, log_level.upper(), logging.INFO))

    # Create console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, log_level.upper(), logging.INFO))

    # Set formatter
    formatter = LogFormatter()
    console_handler.setFormatter(formatter)

    # Add handler
    logger.addHandler(console_handler)

    return logger


# Create application logger
logger = get_logger(__name__)
