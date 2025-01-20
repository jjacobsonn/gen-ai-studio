"""
Example script for interacting with AI Paint Backend API.
This script demonstrates how to use the API to generate images, check task status,
retrieve generated images, and fetch gallery content.
"""

import requests
import time

# Base URL for the API
BASE_URL = "http://127.0.0.1:8000/v1"

# Example of starting an image generation task
def start_image_generation(prompt, options):
    """
    Initiates an image generation task.
    """
    url = f"{BASE_URL}/start-generation"
    payload = {
        "prompt": prompt,
        "options": options,
    }
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        data = response.json()
        print(f"Task started successfully: {data['task_id']}")
        return data["task_id"]
    else:
        print(f"Failed to start task: {response.json()}")
        return None

# Example of checking task status
def check_task_status(task_id):
    """
    Polls the task status until it is complete.
    """
    url = f"{BASE_URL}/check-status/{task_id}"
    while True:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            print(f"Task {task_id} status: {data['status']} ({data.get('progress', 0)}%)")
            if data["status"] == "completed":
                break
            time.sleep(2)  # Poll every 2 seconds
        else:
            print(f"Failed to fetch status: {response.json()}")
            break

# Example of retrieving a generated image
def get_generated_image(task_id, save_path):
    """
    Downloads the generated image for a completed task.
    """
    url = f"{BASE_URL}/get-image/{task_id}"
    response = requests.get(url, stream=True)
    if response.status_code == 200:
        with open(save_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"Image saved to {save_path}")
    else:
        print(f"Failed to retrieve image: {response.json()}")

# Example of fetching gallery images
def fetch_gallery():
    """
    Fetches a list of images in the gallery.
    """
    url = f"{BASE_URL}/gallery"
    response = requests.get(url)
    if response.status_code == 200:
        gallery = response.json()
        print("Gallery images:")
        for image in gallery:
            print(f"- {image['title']}: {image['preview_url']}")
    else:
        print(f"Failed to fetch gallery: {response.json()}")

# Main execution
if __name__ == "__main__":
    # Example: Start image generation
    prompt = "A surreal landscape with vibrant colors"
    options = {
        "width": 512,
        "height": 512,
        "num_inference_steps": 50,
        "cfg_scale": 7.5,
        "solver": "Euler",
        "style": "van_gogh",
    }
    task_id = start_image_generation(prompt, options)

    if task_id:
        # Check the task status
        check_task_status(task_id)

        # Retrieve the generated image
        get_generated_image(task_id, save_path="generated_image.png")

        # Fetch the gallery
        fetch_gallery()