import sys
import os
import base64
from io import BytesIO
from uuid import uuid4
from PIL import Image
import torch

# Ensure the FastAPI app module (`backend/app`) can be found
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

try:
    from backend.app.models.schemas import ImageResponse  # Import FastAPI schema from the new location
except ModuleNotFoundError as e:
    print(f"❌ Cannot find FastAPI app. PYTHONPATH: {sys.path}")
    raise ImportError(f"Ensure FastAPI app exists in {project_root}. Error: {e}")

# Debugging Paths
print(f"🛠️ Debug: sys.path includes {sys.path}")

# Import necessary modules for Flux model conversion
from huggingface_hub import hf_hub_download
from accelerate import init_empty_weights
from accelerate.utils import set_module_tensor_to_device, compute_module_sizes
from diffusers import FluxTransformer2DModel, FluxPipeline
import safetensors.torch
import gc

# IMPORTANT: Use a relative import for our conversion functions
from .convert_nf4_flux import _replace_with_bnb_linear, create_quantized_param, check_quantized_param

# Detect device
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"🚀 Using device: {device}")

# Ensure CPU fallback if no CUDA
if device == "cpu":
    os.environ["BITSANDBYTES_NOWELCOME"] = "1"
    os.environ["CUDA_VISIBLE_DEVICES"] = "-1"

# Setup model identifiers and load state dict with safetensors
model_id = "black-forest-labs/FLUX.1-schnell"
nf4_id = "sayakpaul/flux.1-dev-nf4"
dtype = torch.bfloat16
is_torch_e4m3fn_available = hasattr(torch, "float8_e4m3fn")
ckpt_path = hf_hub_download(nf4_id, filename="diffusion_pytorch_model.safetensors")
original_state_dict = safetensors.torch.load_file(ckpt_path)

# Load Flux model configuration and instantiate model on proper dtype
with init_empty_weights():
    config = FluxTransformer2DModel.load_config(nf4_id)
    model = FluxTransformer2DModel.from_config(config).to(dtype)
    expected_state_dict_keys = list(model.state_dict().keys())

# Replace Linear layers to use quantized bitsandbytes versions
_replace_with_bnb_linear(model, "nf4")

# Load parameters (either as quantized or normally)
for param_name, param in original_state_dict.items():
    if param_name not in expected_state_dict_keys:
        continue

    is_param_float8_e4m3fn = is_torch_e4m3fn_available and param.dtype == torch.float8_e4m3fn
    if torch.is_floating_point(param) and not is_param_float8_e4m3fn:
        param = param.to(dtype)

    if not check_quantized_param(model, param_name):
        set_module_tensor_to_device(model, param_name, device=device, value=param)
    else:
        create_quantized_param(
            model, param, param_name, target_device=device, state_dict=original_state_dict, pre_quantized=True
        )

del original_state_dict
gc.collect()

print("Model size (approx MB):", compute_module_sizes(model)[""] / 1024 / 1024)

# Build the Flux Pipeline from the quantized model
pipe = FluxPipeline.from_pretrained(model_id, transformer=model, torch_dtype=dtype)
if device == "cuda":
    pipe.enable_model_cpu_offload()  # Offload to CPU if needed

def generate_image_with_moons(prompt: str) -> str:
    """Generates an image using the Flux pipeline and returns it as a base64 string."""
    image = pipe(
        prompt,
        height=512,
        width=512,
        guidance_scale=3.5,
        num_inference_steps=50,
        generator=torch.manual_seed(0)
    ).images[0]

    buffered = BytesIO()
    image.save(buffered, format="PNG")
    return base64.b64encode(buffered.getvalue()).decode()

def generate_image(prompt: str) -> ImageResponse:
    """Generates an image and returns an API response."""
    image_data = generate_image_with_moons(prompt)
    image_id = str(uuid4())
    return ImageResponse(image_id=image_id, image_data=image_data)