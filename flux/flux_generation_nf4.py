<<<<<<< HEAD
import torch
from diffusers import FluxTransformer2DModel, FluxPipeline

model_id = "black-forest-labs/FLUX.1-schnell"
nf4_id = "sayakpaul/flux.1-dev-nf4-with-bnb-integration"
model_nf4 = FluxTransformer2DModel.from_pretrained(nf4_id, torch_dtype=torch.bfloat16, cache_dir='./transformers/')
print(model_nf4.dtype)
print(model_nf4.config.quantization_config)

pipe = FluxPipeline.from_pretrained(model_id, transformer=model_nf4, torch_dtype=torch.bfloat16, cache_dir='./models/')
pipe.enable_model_cpu_offload() #save some VRAM by offloading the model to CPU. Remove this if you have enough GPU power

prompt = "A mystic cat with a sign that says hello world!"
image = pipe(prompt, guidance_scale=3.5, num_inference_steps=50, generator=torch.manual_seed(0)).images[0]
image.save("flux-nf4-dev-loaded.png")
||||||| empty tree
=======
import sys
import os
import base64
import time
from io import BytesIO
from uuid import uuid4
from PIL import Image
import torch

# Configure PyTorch memory management
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True,max_split_size_mb:32"
torch.backends.cuda.max_split_size_mb = 32

# Ensure proper imports
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

try:
    from backend.app.models.schemas import ImageResponse
except ModuleNotFoundError as e:
    print(f"❌ Cannot find FastAPI app. PYTHONPATH: {sys.path}")
    raise ImportError(f"Ensure FastAPI app exists in {project_root}. Error: {e}")

print(f"🛠️ Debug: sys.path includes {sys.path}")

# Import necessary modules for model conversion
from huggingface_hub import hf_hub_download
from accelerate import init_empty_weights
from accelerate.utils import set_module_tensor_to_device, compute_module_sizes
from diffusers import FluxTransformer2DModel, FluxPipeline
import safetensors.torch
import gc

# Import conversion functions using relative import
try:
    from flux.convert_nf4_flux import _replace_with_bnb_linear, create_quantized_param, check_quantized_param
except ImportError:
    # Fallback for direct script execution
    from convert_nf4_flux import _replace_with_bnb_linear, create_quantized_param, check_quantized_param

# Setup device and CUDA optimizations
device = "cuda" if torch.cuda.is_available() else "cpu"
if device == "cuda":
    # Enable CUDA optimizations
    torch.backends.cudnn.benchmark = True
    torch.backends.cuda.matmul.allow_tf32 = True
    # Empty cache before starting
    torch.cuda.empty_cache()
    torch.cuda.reset_peak_memory_stats()
print(f"🚀 Using device: {device}")

# Configure CPU fallback if needed
if device == "cpu":
    os.environ["BITSANDBYTES_NOWELCOME"] = "1"
    os.environ["CUDA_VISIBLE_DEVICES"] = "-1"

# Model configuration
model_id = "black-forest-labs/FLUX.1-schnell"
nf4_id = "sayakpaul/flux.1-dev-nf4"
dtype = torch.bfloat16
is_torch_e4m3fn_available = hasattr(torch, "float8_e4m3fn")

def free_memory():
    """Helper to free memory"""
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
        torch.cuda.ipc_collect()
    gc.collect()

def force_cpu_load():
    """Force CPU loading by temporarily disabling CUDA"""
    global device
    old_device = device
    device = "cpu"
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
        gc.collect()
    return old_device

def restore_device(old_device):
    """Restore original device setting"""
    global device
    device = old_device
    if device == "cuda":
        torch.cuda.empty_cache()
        gc.collect()

def get_minimal_config(nf4_id):
    """Get minimal model config for testing"""
    base_config = FluxTransformer2DModel.load_config(nf4_id)
    
    # Keep only the expected configuration parameters
    return base_config

try:
    # Force CPU for initial loading
    original_device = force_cpu_load()
    
    print("📥 Loading checkpoint...")
    ckpt_path = hf_hub_download(nf4_id, filename="diffusion_pytorch_model.safetensors")
    original_state_dict = safetensors.torch.load_file(ckpt_path)

    print("🔄 Initializing minimal test model...")
    config = get_minimal_config(nf4_id)
    
    # Initialize model properly with empty weights
    with init_empty_weights():
        model = FluxTransformer2DModel.from_config(config)
        model.to_empty(device="meta")
        expected_state_dict_keys = list(model.state_dict().keys())

    # Create model instance for actual use
    model = FluxTransformer2DModel.from_config(config)
    model = model.to("cpu")
    model.gradient_checkpointing_enable()

    print("🔧 Converting to quantized format...")
    _replace_with_bnb_linear(model, "nf4")

    # Process in very small chunks
    chunk_size = 2  # Smallest possible chunks
    param_chunks = [list(original_state_dict.items())[i:i + chunk_size] 
                   for i in range(0, len(original_state_dict), chunk_size)]

    print("⚙️ Loading parameters...")
    for chunk_idx, chunk in enumerate(param_chunks):
        free_memory()
        
        for param_name, param in chunk:
            if param_name not in expected_state_dict_keys:
                continue

            try:
                # Force CPU loading
                param = param.to("cpu")
                if torch.is_floating_point(param):
                    param = param.to(dtype)

                if not check_quantized_param(model, param_name):
                    set_module_tensor_to_device(model, param_name, device="cpu", value=param)
                else:
                    create_quantized_param(
                        model, param, param_name, target_device="cpu",
                        state_dict=original_state_dict, pre_quantized=True
                    )
                
                # Clear memory after each parameter
                free_memory()

            except Exception as e:
                print(f"⚠️ Error loading parameter {param_name}: {str(e)}")
                continue

    # Initialize pipeline with CPU optimizations
    print("🚀 Building pipeline...")
    pipe = FluxPipeline.from_pretrained(
        model_id,
        transformer=model,
        torch_dtype=torch.float32,  # Use FP32 for CPU
        device_map="cpu",
        low_cpu_mem_usage=True,
        use_safetensors=True
    )

    def generate_image_with_moons(prompt: str) -> str:
        """Generates an image using CPU-only mode."""
        print(f"🎨 Starting image generation with prompt: {prompt}")
        try:
            free_memory()
            
            # Extreme minimal settings for CPU
            height = 32   # Smallest possible
            width = 32    # Smallest possible
            steps = 2     # Minimum steps
            
            with torch.inference_mode():
                image = pipe(
                    prompt,
                    height=height,
                    width=width,
                    num_inference_steps=steps,
                    guidance_scale=1.0,
                    generator=torch.manual_seed(0)
                ).images[0]

                # Upscale tiny image
                image = image.resize((128, 128), Image.LANCZOS)
                
                # Convert to base64
                buffered = BytesIO()
                image.save(buffered, format="PNG")
                return base64.b64encode(buffered.getvalue()).decode()

        except Exception as e:
            print(f"❌ Error: {str(e)}")
            raise

    def generate_image(prompt: str) -> ImageResponse:
        """Generates an image and returns an API response."""
        image_data = generate_image_with_moons(prompt)
        image_id = str(uuid4())
        return ImageResponse(image_id=image_id, image_data=image_data)

except Exception as e:
    print(f"❌ Error during model initialization: {str(e)}")
    raise

if __name__ == "__main__":
    # Test the pipeline directly
    try:
        test_prompt = "A test image of a sunset"
        print(f"🧪 Testing pipeline with prompt: {test_prompt}")
        response = generate_image(test_prompt)
        print("✅ Test successful!")
    except Exception as e:
        print(f"❌ Test failed: {str(e)}")
>>>>>>> 2bab29123377aee040eb678c198d3e247dd89907
