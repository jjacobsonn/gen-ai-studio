# Artifact 1 - MVP

## Project Demo

<img src="assets/images/yt-demo.png" alt="YouTube Interface with Video of Project Demo" width="500px" style="object-fit: contain;">

Click the link below to view the project demo on YouTube:
[Artifact 1 - Demo](https://youtu.be/uEcWHuvS0wY)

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

## Backend - FastAPI (main.py)

- **Core Functionality**:
    - Powers image generation with Stable Diffusion.
    - Handles API requests and background tasks.

- **Key Code: Loading Stable Diffusion**:

    ```
    pipeline = StableDiffusionPipeline.from_pretrained("CompVis/stable-diffusion-v1-4")
    if torch.cuda.is_available():
        pipeline.to("cuda")
    else:
        pipeline.to("cpu")
    ```
- **Explanation**: Loads the model and uses GPU if available for speed, falls back to CPU otherwise.

## Backend - Start Image Generatio

- **Endpoint:** `/start-generation`

    ```
    @app.post("/start-generation")
    async def start_generation(request: GenerationRequest, background_tasks: BackgroundTasks):
        task_id = str(uuid4())
        background_tasks.add_task(generate_image, request.prompt, task_id)
        return {"task_id": task_id}
    ```
- **What It Does**:
    - Takes a prompt (e.g., "A sunset over snowy mountains").
    - Assigns a unique task ID.
    - Runs generation in the background to keep the API responsive.

- **Why It’s Cool**: Non-blocking design for a smooth user experience.

## Backend - Generating and Saving Images

- **Function:** `generate_image`

    ```
    def generate_image(prompt: str, task_id: str):
        image = pipeline(prompt, height=512, width=512).images[0]
        file_path = os.path.join(result_dir, f"{task_id}.png")
        image.save(file_path)
    ```
- **How It Works**:
    - Uses Stable Diffusion to create a 512x512 image from the prompt.
    - Saves it to the generated_results folder with the task ID.

- **Key Feature**: Persistent storage for later retrieval.

## Frontend - Streamlit (app.py)

- **Purpose**: Provides an interactive UI to input prompts and view images.
- **Key Code: User Input**:

    ```
    user_input = st.text_input("Type a creative prompt...")
    if user_input:
        st.session_state["chat_history"].append({"role": "user", "content": user_input})
        fetch_generated_image(user_input, placeholder_idx)
    ```
- **Explanation**: Captures the user’s prompt and triggers image generation.

## Frontend - Fetching and Displaying Images

- **Function:** `fetch_generated_image`

    ```
    def fetch_generated_image(prompt, placeholder_idx):
        response = requests.post(f"{BACKEND_URL}/start-generation", json={"prompt": prompt})
        task_id = response.json()["task_id"]
        while progress < 100:
            status_response = requests.get(f"{BACKEND_URL}/check-status/{task_id}")
            progress = status_response.json()["progress"]
        image = Image.open(BytesIO(requests.get(f"{BACKEND_URL}/get-result/{task_id}").content))
    ```
- **What It Does**:
    - Sends the prompt to the backend.
    - Polls until the image is ready, then displays it.

- **Highlight**: Real-time feedback via polling.

## Frontend - Black-and-White Conversion

- **Conversion Feature**:

    ```
    if st.button("Convert to Black-and-White"):
        buffer = BytesIO()
        message["content"].save(buffer, format="PNG")
        response = requests.post(f"{BACKEND_URL}/convert-to-bw", files={"file": ...})
        bw_image = Image.open(BytesIO(response.content))
        st.image(bw_image, caption="Black-and-White Image")
    ```

- **How It Works**:
    - Sends the generated image to the backend for conversion.
    - Displays the black-and-white result in the UI.

 - **Why It’s Useful**: Adds a unique e-reader-style output.

## Backend - Converting to Black-and-White

- **Endpoint:** `/convert-to-bw`

    ```
    @app.post("/convert-to-bw")
    async def convert_to_bw(file: UploadFile, pixel_size: int = Form(5)):
        image = Image.open(BytesIO(await file.read()))
        grayscale_image = ImageOps.grayscale(image)
        bw_image = small_image.resize(grayscale_image.size, resample=Image.NEAREST)
        bw_image = bw_image.convert("1")
        return StreamingResponse(buffer, media_type="image/png")
    ```

- **Process**:
    - Converts to grayscale, pixelates, and creates a binary (black-and-white) image.

- **Key Feature**: Enhances images for a distinct style.

## Putting It All Together

- **Workflow**:
    1. User enters a prompt in Streamlit.
    2. Backend generates the image with Stable Diffusion.
    3. Image is saved and fetched by the frontend.
    4. Optional: Convert to black-and-white.

- **Output**: Images stored in generated_results folder.