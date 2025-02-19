from fastapi import APIRouter
from ..models.schemas import ImageRequest, ImageResponse, HealthCheckResponse
from ..services.image_service import generate_image  # Now correctly calls Moons' pipeline

router = APIRouter()

@router.post("/generate-image", response_model=ImageResponse)
def generate_image_endpoint(request: ImageRequest):
    """Generates an image based on the given prompt using Moons' pipeline."""
    return generate_image(request.prompt)

@router.get("/health-check", response_model=HealthCheckResponse)
def health_check():
    """Returns API health status."""
    return {"status": "running"}

# ---- OLD CODE (Commented for reference) ----
# from ..services.old_image_service import generate_image
# 
# @router.post("/generate-image", response_model=ImageResponse)
# def generate_image_endpoint(request: ImageRequest):
#     """Generates an image based on the given prompt (OLD METHOD)."""
#     return generate_image(request.prompt)