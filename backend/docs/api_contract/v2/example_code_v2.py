import requests
import grpc
import image_pb2
import image_pb2_grpc
import os
import time
from PIL import Image
from io import BytesIO

BASE_URL = "http://127.0.0.1:8000/v1"  # FastAPI backend URL
GRPC_SERVER = "127.0.0.1:5005"  # Moon's gRPC server

# Start Image Generation Task via FastAPI
def start_image_generation(prompt, options):
    """
    Starts an AI-painted image generation task via FastAPI.
    """
    url = f"{BASE_URL}/generate"
    payload = {
        "prompt": prompt,
        "style": options["style"],
        "artist": options["artist"],
        "width": options.get("width", 512),
        "height": options.get("height", 512),
        "iterations": options.get("iterations", 1),
    }
    response = requests.post(url, json=payload)
    if response.status_code == 200:
        task_id = response.json()["id"]
        print(f"Image generation task started. Task ID: {task_id}")
        return task_id
    else:
        print(f"Error starting task: {response.json()}")
        return None


# Poll Task Status
def check_task_status(task_id):
    """
    Polls the FastAPI backend for task status until completion.
    """
    url = f"{BASE_URL}/status/{task_id}"
    while True:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            status = data["status"]
            print(f"Task {task_id} Status: {status}")
            if status == "Completed":
                return data["result_url"]
            elif status == "Failed":
                print("Task failed.")
                return None
            time.sleep(2)
        else:
            print(f"Failed to fetch task status: {response.json()}")
            return None


# Download Image via gRPC
def download_generated_image_grpc(result_url, output_path):
    """
    Downloads the generated image using Moon's gRPC protocol.
    """
    # Open a gRPC channel
    channel = grpc.insecure_channel(GRPC_SERVER)
    stub = image_pb2_grpc.ImageServerStub(channel)

    # Send the request
    request = image_pb2.FluxImage(name="GeneratedImage", type="png")
    response = stub.setImage(request)

    # Save the image
    img = Image.open(BytesIO(response.data))
    img.save(output_path, "PNG")
    print(f"Image saved to {output_path}")


# Fetch Dropdown Options
def fetch_dynamic_dropdowns(dropdown_type):
    """
    Fetches dropdown options dynamically from the backend.
    """
    url = f"{BASE_URL}/dropdowns/{dropdown_type}"
    response = requests.get(url)
    if response.status_code == 200:
        options = response.json()
        print(f"Dropdown options for {dropdown_type}: {options}")
        return options
    else:
        print(f"Failed to fetch dropdown options: {response.json()}")
        return []


# Main Execution
if __name__ == "__main__":
    # 1: Start an Image Generation Task
    prompt = "A surreal landscape in Van Gogh's style"
    options = {
        "style": "Impressionism",
        "artist": "Van Gogh",
        "width": 512,
        "height": 512,
        "iterations": 1,
    }
    task_id = start_image_generation(prompt, options)

    if task_id:
        # 2: Poll the Task Status
        result_url = check_task_status(task_id)

        # 3: Retrieve the Generated Image (via gRPC)
        if result_url:
            download_generated_image_grpc(result_url, output_path="generated_image_v2.png")

        # 4: Fetch Dropdown Options
        fetch_dynamic_dropdowns("styles")
