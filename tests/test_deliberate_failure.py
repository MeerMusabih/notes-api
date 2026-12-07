"""Temporary test used to prove that CI failures block merging.

This file is removed again in the follow-up commit; it deliberately asserts
something false so the workflow turns red.
"""

from fastapi.testclient import TestClient


def test_health_returns_down_on_purpose(client: TestClient) -> None:
    response = client.get("/health")

    assert response.json() == {"status": "down"}, "deliberate failure to prove the CI gate works"
