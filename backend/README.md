# AI-Paint FastAPI Backend

## Overview

This FastAPI service handles AI-generated image requests. Currently, it returns a placeholder image but will later integrate with Moon’s CUDA/gRPC model.

## Directory Structure
```
    /fastapi
    │── /app
    │   │── /api            # API routes (endpoints)
    │   │── /services       # Business logic (image gen, gRPC calls)
    │   │── /models         # Pydantic schemas (data validation)
    │   │── main.py         # FastAPI entrypoint
    │── /grpc_generated     # gRPC protobuf-generated files
    │── /docs               # API contract & documentation
    │   │── api_contract    # Endpoint contracts and Duke collaboration notes
    │── /legacy             # Old/discarded code
    │── test_generate_image.py  # Local test script for image generation
    │── requirements.txt    # Dependencies
    │── docker-compose.yaml # Multi-Container setup
    │── Dockerfile          # Containerization setup
    │── README.md           # This file
```

## Setup & Running Locally
### 1. Install Dependencies
First, install all required Python packages using:
```bash
pip install -r requirements.txt
```
This ensures that FastAPI, gRPC, and other dependencies are installed.

### 2. Start the FastAPI Server
Run the following command to start the API:
```bash
uvicorn app.main:app --reload
```
- **API Documentation (Swagger UI):**  
  Once running, open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) in a browser.  
  This interactive UI allows you to test API endpoints.

  <p>
    <img src="docs/images/img-2.png" alt="Swagger UI" width="380" height="auto">
  </p>

- **Health Check Endpoint:**  
  To confirm the server is running, use:
  ```bash
  curl http://127.0.0.1:8000/health-check
  ```
  Expected response:
  ```json
  { "status": "running" }
  ```

    <p>
      <img src="docs/images/img-3.png" alt="Swagger UI Health Check Endpoint" width="550" height="auto">
    </p>

### 3. Running FastAPI with Docker

To run the FastAPI backend in a Docker container:

```bash
docker build -t fastapi-app .
docker run -p 8000:8000 fastapi-app
```

- The API will be available at **[http://127.0.0.1:8000](http://127.0.0.1:8000)**
- Swagger UI can be accessed at **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**
- To stop the container, use `CTRL+C` or run:
  ```bash
  docker ps  # Find the container ID
  docker stop <container_id>
  ```

### 4. Test Image Generation
To generate a placeholder image, send a **POST request** with a text prompt:
```bash
curl -X 'POST' 'http://127.0.0.1:8000/generate-image' -H 'Content-Type: application/json' -d '{"prompt": "A futuristic cyberpunk city"}'
```
**Expected Response:**  
The API returns a **Base64-encoded image** inside a JSON response:
```json
{
  "image_id": "f0b8e3d9-82a1-4715-bb8e-f9658f6f32e8",
  "image_data": "<Base64-encoded image>"
}
```
This is currently a **red placeholder image**.

### 5. Test Image Decoding
To verify the API returns a valid image, run:
```bash
python3 test_generate_image.py
```
- This script **sends a request** to the FastAPI server.
- It **decodes and displays** the received image.
- Expected result: **A red placeholder image appears**.

  <p>
    <img src="docs/images/img-1.png" alt="Test Run" width="600" height="auto">
  </p>

## API Endpoints
| Method | Endpoint            | Description |
|--------|---------------------|-------------|
| **GET** | `/health-check`      | Check API status |
| **POST** | `/generate-image`    | Generates an image (placeholder for now) |

## Next Steps
1. Verify FastAPI & placeholder work
2. Duke integrates Streamlit frontend
3. Swap placeholder for Moon’s CUDA/gRPC model
