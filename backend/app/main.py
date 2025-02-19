import sys
from fastapi import FastAPI
from .api.routes import router
import torch
from flux.flux_generation_nf4 import pipe

print(f"🛠️ Debug: sys.path includes {sys.path}")

app = FastAPI(title="AI-Paint Backend", version="1.0.0")

# Preload the model
device = "cuda" if torch.cuda.is_available() else "cpu"
pipe.to(device)
if device == "cuda":
    pipe.enable_model_cpu_offload()

# Register API routes
app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    print(f"🛠️ Debug: PYTHONPATH is {sys.path}")
    uvicorn.run(app, host="0.0.0.0", port=8000)