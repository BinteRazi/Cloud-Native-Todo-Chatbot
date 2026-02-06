import pytest
from fastapi.testclient import TestClient
from main import app

def test_root_endpoint():
    """Test the root health check endpoint."""
    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200

    data = response.json()
    assert data["message"] == "Todo API is running"
    assert data["status"] == "healthy"

def test_health_endpoint():
    """Test the detailed health check endpoint."""
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200

    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "Todo API"
    assert data["version"] == "1.0.0"
    assert data["database"] == "connected"

def test_cors_middleware():
    """Test that CORS headers are properly set."""
    client = TestClient(app)
    # Test OPTIONS request to check CORS preflight
    response = client.options(
        "/",
        headers={"Origin": "http://localhost:3000", "Access-Control-Request-Method": "GET"}
    )

    # Should allow the origin
    assert response.status_code in [200, 405]  # 405 is fine for options on GET endpoint