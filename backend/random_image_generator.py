from fastapi import FastAPI
import random
import os
import time
import requests

app = FastAPI(title="Random Image Generator", version="1.0.0")

# Base API URL - update this if needed
BASE_URL = "http://127.0.0.1:8000"

# Predefined lists for random prompt generation
SUBJECTS = ["a medieval knight", "a futuristic spaceship", "a cyberpunk hacker", "a giant dragon"]
SETTINGS = ["in a dense forest", "over a neon-lit city", "exploring an ancient temple", "flying over mountains"]
STYLES = ["Van Gogh style", "watercolor painting", "oil painting", "cyberpunk style"]

# Directory to save images
SAVE_DIR = "generated_images"
os.makedirs(SAVE_DIR, exist_ok=True)

def generate_random_prompt():
    """Creates a random prompt from predefined lists."""
    return f"{random.choice(SUBJECTS)} {random.choice(SETTINGS)} in {random.choice(STYLES)}."

def start_image_generation(prompt: str):
    """Sends a request to generate an image based on the given prompt."""
    url = f"{BASE_URL}/generate-image"
    payload = {"prompt": prompt}

    response = requests.post(url, json=payload)
    if response.status_code == 200:
        data = response.json()
        print(f"Task started: {data['image_id']} for prompt: {prompt}")
        return data["image_id"]
    else:
        print(f"Failed to start task: {response.json()}")
        return None

def download_image(image_id: str):
    """Downloads the generated image for a completed task."""
    url = f"{BASE_URL}/get-image/{image_id}"
    response = requests.get(url, stream=True)

    if response.status_code == 200:
        file_path = os.path.join(SAVE_DIR, f"generated_image_{image_id}.png")
        with open(file_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"Image saved as {file_path}")
    else:
        print(f"Failed to retrieve image: {response.json()}")

@app.post("/generate-random-images/{num_images}")
def bulk_generate_images(num_images: int):
    """Generates multiple images using random prompts."""
    task_ids = []

    for _ in range(num_images):
        prompt = generate_random_prompt()
        task_id = start_image_generation(prompt)
        if task_id:
            task_ids.append(task_id)

    # Download images after a delay (mocking async processing)
    time.sleep(5)

    for task_id in task_ids:
        download_image(task_id)

    return {"message": f"{num_images} images generated successfully."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8081, reload=True)
