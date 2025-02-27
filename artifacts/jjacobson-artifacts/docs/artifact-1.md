# Artifact 1 - MVP

## Getting Started

How It Runs:

- **Clone repo**: `git clone https://github.com/spencer-thompson/ai-paint.git`
- **Navigate**: `cd ai-paint/mvp`
- **Virtual env**: `python3 -m venv env` & activate it.
- **Install**: `pip install -r requirements.txt`
- **Backend**: `uvicorn main:app --reload`
- **Frontend**: `streamlit run app.py` (in `mvp/streamlit`).

### Why This Matters: Sets up a local environment to generate and view images.


## Key Parts of Artifact Explained

1. `main.py` (FastAPI Backend):
    - **Stable Diffusion Setup**: Loads the model and optimizes for CPU or GPU, ensuring flexibility across hardware.
    - **Endpoints**: `/start-generation` kicks off the process asynchronously, while `/get-result/{task_id}` delivers the finished image. The background task system keeps the API responsive.
    - **Image Saving**: Generated images are stored in `generated_results`, making them accessible later.

2. `mvp/streamlit/app.py` (Streamlit Frontend):
    - *User Interaction*: A text input captures prompts, triggering the generation process.
    - **Polling Mechanism**: Continuously checks the backend for task completion, then displays the image.
    - **Black-and-White Conversion**: Integrates with the backend to transform images, enhancing usability.

## Core Functionality

- **Core Functionality**:
    - Powers image generation with Stable Diffusion.
    - Handles API requests and background tasks.

