from fastapi import FastAPI, HTTPException, UploadFile, Form, BackgroundTasks
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from diffusers import StableDiffusionPipeline
import torch
from io import BytesIO
from PIL import Image, ImageOps, ImageEnhance
from uuid import uuid4
import os
import time
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI()

# Initialize Stable Diffusion pipeline
pipeline = StableDiffusionPipeline.from_pretrained("CompVis/stable-diffusion-v1-4")

if torch.cuda.is_available():
    pipeline.to("cuda")
    pipeline.enable_attention_slicing()
else:
    pipeline.to("cpu")
    logging.info("CUDA is not available; using CPU instead.")

# Task tracking dictionary
task_status = {}
result_dir = "generated_results"

# Ensure the result directory exists
os.makedirs(result_dir, exist_ok=True)

class GenerationRequest(BaseModel):
    prompt: str

@app.get("/")
async def root():
    return {
        "message": "Welcome to the AI Paint MVP! Endpoints: /start-generation, /check-status/{task_id}, /get-result/{task_id}, /convert-to-bw"
    }

@app.post("/start-generation")
async def start_generation(request: GenerationRequest, background_tasks: BackgroundTasks):
    task_id = str(uuid4())
    task_status[task_id] = {"progress": 0, "status": "Starting image generation"}
    logging.info(f"Task {task_id} created with prompt: {request.prompt}")
    background_tasks.add_task(generate_image, request.prompt, task_id)
    return {"task_id": task_id}

@app.get("/check-status/{task_id}")
async def check_status(task_id: str):
    if task_id not in task_status:
        raise HTTPException(status_code=404, detail="Task ID not found")
    return task_status[task_id]

@app.get("/get-result/{task_id}")
async def get_result(task_id: str):
    if task_id not in task_status:
        raise HTTPException(status_code=404, detail="Task ID not found")

    if task_status[task_id]["status"] != "Generation complete!":
        raise HTTPException(status_code=404, detail="Task not completed yet")

    file_path = task_status[task_id].get("file_path")
    if not file_path or not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Generated image not found")

    logging.info(f"Serving result for task {task_id} from {file_path}")
    return StreamingResponse(open(file_path, "rb"), media_type="image/png")

@app.post("/convert-to-bw")
async def convert_to_bw(file: UploadFile, pixel_size: int = Form(5)):
    try:
        image = Image.open(BytesIO(await file.read()))
        grayscale_image = ImageOps.grayscale(image)

        # Enhance contrast for clarity
        enhancer = ImageEnhance.Contrast(grayscale_image)
        grayscale_image = enhancer.enhance(2.0)

        small_image = grayscale_image.resize(
            (grayscale_image.width // pixel_size, grayscale_image.height // pixel_size),
            resample=Image.BOX
        )

        bw_image = small_image.resize(grayscale_image.size, resample=Image.NEAREST)
        bw_image = bw_image.convert("1")

        buffer = BytesIO()
        bw_image.save(buffer, format="PNG")
        buffer.seek(0)

        return StreamingResponse(buffer, media_type="image/png")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error converting image: {str(e)}")

def generate_image(prompt: str, task_id: str):
    try:
        logging.info(f"Generating image for task {task_id}...")
        task_status[task_id]["status"] = "Image generation in progress"

        # Generate the image
        image = pipeline(prompt, height=512, width=512, num_inference_steps=50).images[0]

        # Save the image to a file
        file_path = os.path.join(result_dir, f"{task_id}.png")
        logging.info(f"Saving image for task {task_id} to {file_path}...")
        image.save(file_path)

        # Update the task status
        task_status[task_id]["file_path"] = file_path
        task_status[task_id]["progress"] = 100
        task_status[task_id]["status"] = "Generation complete!"
        logging.info(f"Task {task_id} completed successfully.")
    except Exception as e:
        task_status[task_id]["progress"] = 0
        task_status[task_id]["status"] = f"Error: {str(e)}"
        logging.error(f"Task {task_id} failed with error: {e}")
