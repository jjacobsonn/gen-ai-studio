import pytest
from fastapi.testclient import TestClient
from backend.app.main import app  # Use absolute import

@pytest.fixture
def client():
    """Create test client fixture"""
    return TestClient(app)

def test_minimal_api(client):
    """Test image generation endpoint"""
    # Test with minimal data
    response = client.post(
        "/generate-image",
        json={"prompt": "test"}
    )
    
    # Basic validation
    assert response.status_code == 200
    data = response.json()
    assert "image_id" in data
    assert "image_data" in data
    assert isinstance(data["image_id"], str)
    assert isinstance(data["image_data"], str)

def test_generate_image():
    """Test basic image generation endpoint"""
    client = TestClient(app)
    
    response = client.post(
        "/generate-image",
        json={"prompt": "test prompt"}
    )
    
    # Basic response validation
    assert response.status_code == 200
    data = response.json()
    assert "image_id" in data
    assert "image_data" in data