from fastapi import APIRouter
from app.models.schemas import ImageRequest, ImageResponse, HealthCheckResponse
# from app.services.image_service import generate_image # OLD
from app.services.image_service_moon import generate_image  # NEW (Testing Moon's model)

router = APIRouter()

@router.post("/generate-image", response_model=ImageResponse)
def generate_image_endpoint(request: ImageRequest):
    """Generates an image based on the given prompt."""
    return generate_image(request.prompt)

@router.get("/health-check", response_model=HealthCheckResponse)
def health_check():
    """Returns API health status."""
    return {"status": "running"}