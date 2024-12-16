# AI Paint: Real-Time Image Generator

<p align="center">
  <img src="assets/images/icon.png" alt="Art Icon" width="150px" style="object-fit: contain;">
</p>

AI Paint generates images using Stable Diffusion and converts them to black-and-white format. It features a FastAPI backend and a Streamlit frontend for real-time interaction.

## Features
- Generate AI-based images with Stable Diffusion.
- Convert images to black-and-white (e-reader style).
- FastAPI backend and Streamlit UI.
- CPU and GPU compatibility.

## Table of Contents
- [Installation](#installation)
- [Setup](#setup)
- [Usage](#usage)
- [Architecture](#architecture)
- [Endpoints](#endpoints)
- [Future Enhancements](#future-enhancements)
- [Notes](#notes)

## Installation

Please make sure you follow these steps **IN EXACT ORDER** and **DO ALL OF THEM** or your program may not behave the same!!

1. **Clone Repository:**
   ```bash
   git clone https://github.com/spencer-thompson/ai-paint.git
   cd ai-paint/mvp
   ```

2. **Virtual Environment:**
   ```bash
   python3 -m venv env
   source env/bin/activate    # Linux/macOS
   env\Scripts\activate     # Windows
   ```

3. **Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Setup

### Backend (FastAPI)
**First Terminal:**
1. Navigate to `mvp`:
   ```bash
   cd ai-paint/mvp
   source env/bin/activate   # Activate venv
   ```
2. Start FastAPI:
   ```bash
   uvicorn main:app --reload
   ```
3. Backend URL:  
   `http://127.0.0.1:8000`

### Frontend (Streamlit)
**Second Terminal:**
1. Navigate to `mvp/streamlit`:
   ```bash
   cd ai-paint/mvp/streamlit
   source ../env/bin/activate   # Activate venv
   ```
2. Start Streamlit:
   ```bash
   streamlit run app.py
   ```
3. Frontend URL:  
   `http://127.0.0.1:8501`

## Usage

<p align="center">
<table>
  <tr>
    <td align="center"><img src="assets/images/example-2.png" alt="Image Generation 1" width="90%"></td>
    <td align="center"><img src="assets/images/example-3.png" alt="Image Generation 2" width="90%"></td>
  </tr>
</table>
</p>

### Generate an Image
1. Enter a creative prompt (e.g., "A sunset over snowy mountains").
2. Click **Generate Image**.
3. View and download the generated image.

### Convert to Black-and-White


<img src="assets/images/example-4.png" alt="Converted Black & White Image" width="250px" style="object-fit: contain;">

1. Click **Convert to Black-and-White**.
2. View and save the updated image.

## Architecture

The system flow of AI Paint:

<img src="assets/images/diagram.png" alt="Lucid System Architecture Diagram" width="400px" style="object-fit: contain;">

[View Architecture Diagram on Lucidchart](https://lucid.app/lucidchart/af1b2ebd-bcae-4f97-a187-0db43988c04c/edit?viewport_loc=-598%2C64%2C2368%2C1238%2C0_0&invitationId=inv_43274508-3579-4b3f-b24a-f3311b3837d1)

## Endpoints

### **POST /start-generation**
- **Description:** Start generating an image.
- **Parameters:** `prompt` (string)  
- **Response:** `task_id` (string)

### **GET /check-status/{task_id}**
- **Description:** Check generation progress.
- **Parameters:** `task_id`  
- **Response:** Progress and status.

### **GET /get-result/{task_id}**
- **Description:** Retrieve the generated image.
- **Parameters:** `task_id`  
- **Response:** Image (PNG).

### **POST /convert-to-bw**
- **Description:** Convert image to black-and-white.
- **Parameters:**  
   - `file`: Uploaded image  
   - `pixel_size`: Pixelation size (default: 5)

## Future Enhancements
- Implement a **chat-style** interface with scrollable input and output history.
- Integrate **GPU support** for faster image generation.
- Use **WebSockets** for real-time progress updates during image generation.
- Add **multi-style art generation** (e.g., watercolor, pixel art, cyberpunk).
- Support **custom dimensions** for various display formats (home decor, wallpapers).
- Introduce a **gallery mode** to save and display art collections.
- Optimize deployment with **Docker** for consistent environments.
- Enhance the **Streamlit** UI with custom layouts, improved styling, and responsive design for a more polished user experience.

## Notes
- **Hardware:** CPU and GPU supported (CUDA auto-detected). GPU usage is recommended for faster image generation.
- **Dependencies:** Python 3.8+ required. Ensure compatibility of `torch` with your hardware.
- **Image Generation Time:** Depending on your hardware, image generation may take **10-35 minutes**. Be patient as the process runs in the background.
- **Virtual Environment:** Always activate the virtual environment (`venv`) before running the backend or frontend to avoid dependency conflicts.
- **Requirements File:** Use `requirements.txt` to install all necessary dependencies:
  ```bash
  pip install -r requirements.txt
  ```
- **Troubleshooting:** If dependencies are missing or outdated, reinstall them manually.

## Quick Start
1. Clone, setup, and install.
2. Run the backend and frontend.
3. Enter a prompt, generate, and enjoy!