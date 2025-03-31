import os
import sys
import base64
import torch
import gc
from io import BytesIO
from uuid import uuid4
from PIL import Image
from diffusers import FluxPipeline
from convert_nf4_flux import _replace_with_bnb_linear, create_quantized_param, check_quantized_param
from huggingface_hub import hf_hub_download
import safetensors.torch
from accelerate.utils import set_module_tensor_to_device
from app.models.schemas import ImageResponse

# Set up CUDA device
device = "cuda" if torch.cuda.is_available() else "cpu"

# Load Moon’s Flux Model
model_id = "black-forest-labs/FLUX.1-schnell"
nf4_id = "sayakpaul/flux.1-dev-nf4"
dtype = torch.bfloat16

# Load model weights
ckpt_path = hf_hub_download(nf4_id, filename="diffusion_pytorch_model.safetensors")
original_state_dict = safetensors.torch.load_file(ckpt_path)

# Load the model
from diffusers import FluxTransformer2DModel

config = FluxTransformer2DModel.load_config(nf4_id)
model = FluxTransformer2DModel.from_config(config).to(dtype)

_replace_with_bnb_linear(model, "nf4")

for param_name, param in original_state_dict.items():
    if param_name in model.state_dict().keys():
        param = param.to(dtype)
        if not check_quantized_param(model, param_name):
            set_module_tensor_to_device(model, param_name, device=0, value=param)
        else:
            create_quantized_param(model, param, param_name, target_device=0, state_dict=original_state_dict, pre_quantized=True)

# Clean up memory
del original_state_dict
gc.collect()

# Initialize the FluxPipeline
pipe = FluxPipeline.from_pretrained(model_id, transformer=model, torch_dtype=dtype)
pipe.to(device)
pipe.enable_model_cpu_offload()

def generate_image(prompt: str) -> ImageResponse:
    """Generates an image using Moon's AI model based on a given prompt."""
    try:
        # Generate image using FluxPipeline
        image = pipe(prompt, guidance_scale=3.5, num_inference_steps=50, generator=torch.manual_seed(0)).images[0]

        # Convert image to Base64
        buffered = BytesIO()
        image.save(buffered, format="PNG")
        encoded_image = base64.b64encode(buffered.getvalue()).decode()

        image_id = str(uuid4())
        return ImageResponse(image_id=image_id, image_data=encoded_image)

    except Exception as e:
        print(f"Error generating image: {e}")
        return ImageResponse(image_id="error", image_data="")