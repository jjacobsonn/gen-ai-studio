from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import asyncio

from utils.task_manager import create_task, get_task_status
from utils.generator import mock_image_generation

app = FastAPI()

# Data models for requests and responses
class GenerationOptions(BaseModel):
    width: int = 512
    height: int = 512
    num_inference_steps: int = 50
    cfg_scale: float = 7.5
    solver: str = "Euler"
    style: str = "van_gogh"

class GenerationRequest(BaseModel):
    prompt: str
    options: GenerationOptions

class TaskStatusResponse(BaseModel):
    task_id: str
    status: str
    progress: int

@app.post("/v1/start-generation")
async def start_generation(request: GenerationRequest):
    """
    Start a new image generation task.
    """
    task_id = create_task(request.prompt, request.options.dict())
    asyncio.create_task(mock_image_generation(task_id))  # Run generation in the background
    return {"task_id": task_id, "status": "Task initiated successfully"}

@app.get("/v1/check-status/{task_id}", response_model=TaskStatusResponse)
async def check_task_status(task_id: str):
    """
    Check the status of an ongoing task.
    """
    task = get_task_status(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {
        "task_id": task_id,
        "status": task["status"],
        "progress": task["progress"],
    }

# Run the application using uvicorn for local testing
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
