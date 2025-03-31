import os
import torch
import bitsandbytes as bnb
from transformers.quantizers.quantizers_utils import get_module_from_name
import torch.nn as nn
from accelerate import init_empty_weights

# Update memory management configuration
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True,max_split_size_mb:32"
torch.backends.cuda.max_split_size_mb = 32

# Detect if a GPU is available and fallback to CPU
USE_CUDA = torch.cuda.is_available()
DEVICE = torch.device("cuda" if USE_CUDA else "cpu")

# Add memory optimization settings
if USE_CUDA:
    torch.backends.cudnn.benchmark = True
    torch.backends.cuda.matmul.allow_tf32 = True
    torch.backends.cudnn.deterministic = False
    torch.cuda.empty_cache()
    
    # Set memory allocator
    if hasattr(torch.cuda, 'memory_stats'):
        torch.cuda.memory.set_per_process_memory_fraction(0.8)

print(f"🔹 Using device: {DEVICE}")

def _replace_with_bnb_linear(model, method="nf4", has_been_replaced=False):
    """Replaces Linear layers with quantized bitsandbytes layers."""
    for name, module in model.named_children():
        if isinstance(module, nn.Linear):
            with init_empty_weights():
                in_features = module.in_features
                out_features = module.out_features

                if method == "llm_int8":
                    model._modules[name] = bnb.nn.Linear8bitLt(
                        in_features,
                        out_features,
                        module.bias is not None,
                        has_fp16_weights=False,
                        threshold=6.0,
                    )
                else:
                    model._modules[name] = bnb.nn.Linear4bit(
                        in_features,
                        out_features,
                        module.bias is not None,
                        compute_dtype=torch.bfloat16,
                        compress_statistics=False,
                        quant_type="nf4",
                    )

                has_been_replaced = True
                model._modules[name].source_cls = type(module)
                model._modules[name].requires_grad_(False)

        if len(list(module.children())) > 0:
            _, has_been_replaced = _replace_with_bnb_linear(
                module, method=method, has_been_replaced=has_been_replaced
            )

    return model, has_been_replaced

def check_quantized_param(model, param_name: str) -> bool:
    """Checks if a parameter is already quantized."""
    module, tensor_name = get_module_from_name(model, param_name)
    if isinstance(module._parameters.get(tensor_name, None), bnb.nn.Params4bit):
        return True
    elif isinstance(module, bnb.nn.Linear4bit) and tensor_name == "bias":
        return True
    else:
        return False

def create_quantized_param(
    model,
    param_value: torch.Tensor,
    param_name: str,
    target_device=None,
    state_dict=None,
    unexpected_keys=None,
    pre_quantized=False
):
    """Creates and assigns a quantized parameter with memory optimization."""
    if target_device is None or (target_device == "cuda" and not USE_CUDA):
        target_device = "cpu"

    try:
        if target_device == "cuda":
            torch.cuda.empty_cache()  # Clear CUDA cache before allocation

        print(f"🛠️ Assigning `{param_name}` to device: {target_device}")
        
        module, tensor_name = get_module_from_name(model, param_name)
        
        if tensor_name not in module._parameters:
            raise ValueError(f"{module} does not have a parameter or buffer named {tensor_name}.")

        old_value = getattr(module, tensor_name)

        if tensor_name == "bias":
            new_value = param_value.to(target_device) if param_value is not None else old_value.to(target_device)
            new_value = torch.nn.Parameter(new_value, requires_grad=old_value.requires_grad)
            module._parameters[tensor_name] = new_value
            return

        if not isinstance(module._parameters[tensor_name], bnb.nn.Params4bit):
            raise ValueError("This function only loads `Linear4bit components`.")

        if old_value.device == torch.device("meta") and target_device != "meta" and param_value is None:
            raise ValueError(f"{tensor_name} is on the meta device, we need a `value` to put in on {target_device}.")

        if pre_quantized:
            if (param_name + ".quant_state.bitsandbytes__fp4" not in state_dict) and (
                    param_name + ".quant_state.bitsandbytes__nf4" not in state_dict
            ):
                raise ValueError(
                    f"Supplied state dict for {param_name} does not contain `bitsandbytes__*` components."
                )

            quantized_stats = {}
            for k, v in state_dict.items():
                if param_name + "." in k and k.startswith(param_name):
                    quantized_stats[k] = v
                    if unexpected_keys is not None and k in unexpected_keys:
                        unexpected_keys.remove(k)

            with torch.cuda.amp.autocast() if target_device == "cuda" else torch.no_grad():
                new_value = bnb.nn.Params4bit.from_prequantized(
                    data=param_value.to(target_device),
                    quantized_stats=quantized_stats,
                    requires_grad=False,
                    device=target_device,
                )
        else:
            # Handle CPU fallback with memory optimization
            with torch.no_grad():
                new_value = param_value.to("cpu")
                kwargs = old_value.__dict__
                new_value = bnb.nn.Params4bit(new_value, requires_grad=False, **kwargs).to(target_device)

        module._parameters[tensor_name] = new_value

    except torch.cuda.OutOfMemoryError:
        print(f"⚠️ CUDA OOM for {param_name}, falling back to CPU")
        # Retry on CPU if CUDA OOM occurs
        return create_quantized_param(
            model, param_value, param_name, target_device="cpu",
            state_dict=state_dict, unexpected_keys=unexpected_keys,
            pre_quantized=pre_quantized
        )