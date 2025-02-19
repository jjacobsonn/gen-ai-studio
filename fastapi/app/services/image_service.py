import sys
import os
import base64
from io import BytesIO
from uuid import uuid4
from PIL import Image
import torch
import bitsandbytes as bnb
from app.models.schemas import ImageResponse

flux_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../flux"))
if flux_path not in sys.path:
    sys.path.insert(0, flux_path)  # Ensure Python finds `flux`
print(f"🛠️ Debug: sys.path includes {sys.path}")
if flux_path not in sys.path:
    sys.path.insert(0, flux_path)

print(f"🛠️ Debug: sys.path includes {flux_path}")

try:
    from flux.flux_generation_nf4 import pipe  
except ModuleNotFoundError:
    import flux.flux_generation_nf4 as flux_gen
    pipe = flux_gen.pipe

# ✅ Detect if CUDA is available
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"🚀 Using device: {device}")

# ✅ If no CUDA is available, prevent any GPU-based errors
if device == "cpu":
    os.environ["BITSANDBYTES_NOWELCOME"] = "1"  # Silence GPU warnings
    os.environ["CUDA_VISIBLE_DEVICES"] = "-1"  # Prevent CUDA initialization

try:
    pipe.to(device)  # ✅ Move model to available device
    if device == "cuda":
        pipe.enable_model_cpu_offload()  # ✅ Offload model if needed
except AttributeError:
    print("⚠️ Offload not available, running normally...")

def generate_image_with_moon(prompt: str) -> str:
    """Generates an image using Moon's Flux pipeline and returns it as a base64 string."""
    image = pipe(
        prompt,
        height=256,  # ✅ Lower resolution to reduce memory usage
        width=256,   
        guidance_scale=2.5,  
        num_inference_steps=10,  
        generator=torch.manual_seed(0)  
    ).images[0]

    # Convert PIL image to Base64
    buffered = BytesIO()
    image.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

def generate_image(prompt: str) -> ImageResponse:
    """Generates an image using Moon's model and returns API response."""
    image_data = generate_image_with_moon(prompt)
    image_id = str(uuid4())
    return ImageResponse(image_id=image_id, image_data=image_data)