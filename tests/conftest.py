"""Shared pytest fixtures."""

import pytest
from fastapi.testclient import TestClient

from app.main import app, store


@pytest.fixture(autouse=True)
def clean_store():
    """Give every test an empty in-memory store.

    The application keeps a single process-wide store, so without this each
    test would see notes created by earlier tests.
    """
    store.clear()
    yield
    store.clear()


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)
