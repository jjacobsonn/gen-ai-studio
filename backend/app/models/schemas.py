from pydantic import BaseModel

class ImageRequest(BaseModel):
    """Request model for image generation."""
    prompt: str

class ImageResponse(BaseModel):
    """Response model containing generated image."""
    image_id: str
    image_data: str  # Base64-encoded image

class HealthCheckResponse(BaseModel):
    """Response model for API health check."""
    status: str
