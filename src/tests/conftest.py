import pytest

@pytest.fixture
def api_client():
    from fastapi.testclient import TestClient
    from src.main import app
    return TestClient(app)
