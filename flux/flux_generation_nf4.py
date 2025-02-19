import sys
import os
import base64
from io import BytesIO
from uuid import uuid4
from PIL import Image
import torch

# ✅ Ensure the FastAPI app module (`app`) can be found
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

try:
    from app.models.schemas import ImageResponse # ✅ Import FastAPI schema
except ModuleNotFoundError as e:
    print(f"❌ Cannot find FastAPI app. PYTHONPATH: {sys.path}")
    raise ImportError(f"Ensure FastAPI app exists in {project_root}. Error: {e}")

# ✅ Debugging Paths
print(f"🛠️ Debug: sys.path includes {sys.path}")

# ✅ Import Stable Diffusion Pipeline
from diffusers import StableDiffusionPipeline

try:
    pipe = StableDiffusionPipeline.from_pretrained(
        "CompVis/stable-diffusion-v1-4",
        torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32
    )
except Exception as e:
    raise ImportError(f"Failed to initialize StableDiffusionPipeline. Error: {e}")

# ✅ Detect CUDA availability
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"🚀 Using device: {device}")

# ✅ Ensure CPU fallback if no CUDA
if device == "cpu":
    os.environ["BITSANDBYTES_NOWELCOME"] = "1"
    os.environ["CUDA_VISIBLE_DEVICES"] = "-1"

try:
    pipe.to(device)
    if device == "cuda":
        pipe.enable_model_cpu_offload()  # Save VRAM by offloading parts to CPU
except AttributeError:
    print("⚠️ Offload not available, running normally...")

def generate_image_with_moons(prompt: str) -> str:
    """Generates an image using Moons' Flux pipeline and returns it as a base64 string."""
    image = pipe(
        prompt,
        height=512,  
        width=512,
        guidance_scale=2.5,
        num_inference_steps=20,
        generator=torch.manual_seed(0)  
    ).images[0]

    # Convert PIL image to Base64
    buffered = BytesIO()
    image.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

def generate_image(prompt: str) -> ImageResponse:
    """Generates an image using Moons' model and returns an API response."""
    image_data = generate_image_with_moons(prompt)
    image_id = str(uuid4())
    return ImageResponse(image_id=image_id, image_data=image_data)
