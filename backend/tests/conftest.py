"""Pytest configuration."""

import sys
from pathlib import Path

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest


@pytest.fixture(scope="session")
def setup():
    """Setup test environment."""
    import os
    os.environ["OPENAI_API_KEY"] = "test-key"
    os.environ["DEBUG"] = "True"
