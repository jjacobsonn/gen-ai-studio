import asyncio
from utils.task_manager import update_task_progress

async def mock_image_generation(task_id: str):
    """
    Simulates the image generation process.

    Args:
        task_id (str): The unique task ID.
    """
    progress = 0
    while progress < 100:
        await asyncio.sleep(1)  # Simulate time spent generating the image
        progress += 20
        update_task_progress(task_id, progress)
