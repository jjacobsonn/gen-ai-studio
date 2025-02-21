import sys
import os
import base64
from io import BytesIO
from uuid import uuid4
from PIL import Image
import torch
from ..models.schemas import ImageResponse
from flux.pipeline_wrapper import MoonsPipelineWrapper

# Ensure the flux path is in sys.path
flux_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../flux"))
if flux_path not in sys.path:
    sys.path.insert(0, flux_path)

print(f"🛠️ Debug: sys.path includes {sys.path}")

# Import Moon's pipeline
try:
    from flux.flux_generation_nf4 import pipe, generate_image_with_moons
except ModuleNotFoundError:
    print("❌ Error: Could not import Moon's Flux pipeline")
    raise

# Force CPU-only mode and minimum memory usage
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"  # Disable CUDA completely
os.environ["OMP_NUM_THREADS"] = "2"        # Limit CPU threads
os.environ["MKL_NUM_THREADS"] = "2"        # Limit MKL threads
torch.set_num_threads(2)                   # Limit PyTorch threads

# Detect if CUDA is available
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"🚀 Using device: {device}")

# Create a dummy image generator for testing API integration
def generate_placeholder_image() -> str:
    """Fallback image generator"""
    img = Image.new('RGB', (64, 64), color='blue')
    buffered = BytesIO()
    img.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

def generate_image(prompt: str) -> ImageResponse:
    """Bridge to Moon's image generation code"""
    try:
        # Import Moon's function only when needed
        from flux.flux_generation_nf4 import generate_image_with_moons
        
        # Get image data from Moon's pipeline
        image_data = generate_image_with_moons(prompt)
        
        return ImageResponse(
            image_id=str(uuid4()),
            image_data=image_data
        )
    except Exception as e:
        # Fallback to placeholder if Moon's code fails
        print(f"⚠️ Falling back to placeholder: {str(e)}")
        return ImageResponse(
            image_id=str(uuid4()),
            image_data=generate_placeholder_image()
        )