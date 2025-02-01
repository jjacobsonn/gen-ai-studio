import uuid
from typing import Dict, Optional

# In-memory task storage for demonstration purposes
tasks = {}

def create_task(prompt: str, options: dict) -> str:
    """
    Create a new task for image generation.

    Args:
        prompt (str): The text prompt for the image generation.
        options (dict): Generation options.

    Returns:
        str: The unique task ID.
    """
    task_id = str(uuid.uuid4())
    tasks[task_id] = {
        "status": "in-progress",
        "progress": 0,
        "prompt": prompt,
        "options": options,
    }
    return task_id

def update_task_progress(task_id: str, progress: int):
    """
    Update the progress of an existing task.

    Args:
        task_id (str): The unique task ID.
        progress (int): Progress percentage (0-100).
    """
    if task_id in tasks:
        tasks[task_id]["progress"] = progress
        if progress >= 100:
            tasks[task_id]["status"] = "completed"

def get_task_status(task_id: str) -> Optional[Dict]:
    """
    Retrieve the status of a specific task.

    Args:
        task_id (str): The unique task ID.

    Returns:
        dict: Task details if found, otherwise None.
    """
    return tasks.get(task_id)
