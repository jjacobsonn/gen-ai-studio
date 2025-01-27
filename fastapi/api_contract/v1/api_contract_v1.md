
# `api_contract_v1.md`

## Overview

This document defines the API contract for the **AI Paint Backend**, which powers the core functionalities of the project, such as image generation, task management, and image retrieval. The backend leverages **FastAPI** for building asynchronous APIs that ensure smooth and efficient communication between the frontend and backend services. All endpoints are designed with scalability and modularity in mind, enabling integration with other components, including **Streamlit**-based interfaces and gRPC-based services.

## Base URL

- **Development**: `http://127.0.0.1:8000`
- **Production**: `https://api.ai-paint.com`

## Endpoints

### 1. Start Image Generation
Initiates the image generation process based on user input.

- **Endpoint**: `/v1/start-generation`
- **Method**: `POST`
- **Description**: Starts a new image generation task based on the provided prompt and parameters.

#### Request
- **Body** (JSON):
  ```json
  {
    "prompt": "A surreal landscape with vibrant colors",
    "options": {
      "width": 512,
      "height": 512,
      "num_inference_steps": 50,
      "cfg_scale": 7.5,
      "solver": "Euler",
      "style": "van_gogh"
    }
  }
  ```
- **Field Descriptions**:
  - `prompt` (string): The textual description of the image to generate.
  - `options` (object):
    - `width` (int): Width of the output image (default: 512).
    - `height` (int): Height of the output image (default: 512).
    - `num_inference_steps` (int): Number of steps for inference (default: 50).
    - `cfg_scale` (float): Guidance scale for image generation (default: 7.5).
    - `solver` (string): The iterative algorithm for generation (e.g., "Euler").
    - `style` (string): The artistic style for the image (e.g., "van_gogh").

#### Response
- **Success** (`200 OK`):
  ```json
  {
    "task_id": "abc123",
    "status": "Task initiated successfully"
  }
  ```
- **Error** (`400 Bad Request`):
  ```json
  {
    "error": "Invalid parameters"
  }
  ```

### 2. Check Task Status
Fetches the current status of a specific task.

- **Endpoint**: `/v1/check-status/{task_id}`
- **Method**: `GET`
- **Description**: Retrieves the progress of an ongoing image generation task.

#### Request
- **Path Parameter**:
  - `task_id` (string): The unique identifier for the task.

#### Response
- **Success** (`200 OK`):
  ```json
  {
    "task_id": "abc123",
    "status": "in-progress",
    "progress": 75
  }
  ```
- **Error** (`404 Not Found`):
  ```json
  {
    "error": "Task not found"
  }
  ```

### 3. Retrieve Generated Image
Fetches the generated image for a completed task.

- **Endpoint**: `/v1/get-image/{task_id}`
- **Method**: `GET`
- **Description**: Retrieves the final output image for a task.

#### Request
- **Path Parameter**:
  - `task_id` (string): The unique identifier for the task.

#### Response
- **Success** (`200 OK`):
  - Returns the generated image in PNG format.
- **Error** (`404 Not Found`):
  ```json
  {
    "error": "Task not found or incomplete"
  }
  ```

### 4. Fetch Gallery Images
Retrieves a collection of generated images for showcasing.

- **Endpoint**: `/v1/gallery`
- **Method**: `GET`
- **Description**: Provides metadata and preview URLs for gallery images.

#### Response
- **Success** (`200 OK`):
  ```json
  [
    {
      "image_id": "img001",
      "title": "Dreamy Mountains",
      "preview_url": "https://cdn.ai-paint.com/previews/img001.png"
    },
    {
      "image_id": "img002",
      "title": "Abstract Forest",
      "preview_url": "https://cdn.ai-paint.com/previews/img002.png"
    }
  ]
  ```
- **Error** (`500 Internal Server Error`):
  ```json
  {
    "error": "Unable to fetch gallery images"
  }
  ```

## General API Details

1. **Authentication**:
Authentication will be implemented using API keys for secured access.

2. **Error Handling**:
All errors return a standardized JSON response with `error` fields for easy debugging.

3. **Rate Limiting**:
Endpoints will support configurable rate limits in production environments.

## Design Notes

**Spencer's Code**
- The backend aligns with Spencer's *Docker-based configurations*, leveraging `traefik` for reverse proxying and GPU resource allocation, ensuring seamless deployment in `docker-compose` setups.
- Compatibility is maintained with Spencer's service orchestration for high scalability and secure interactions.

**Moon's Code**
- Image generation pipelines replicate Moon's configurations, utilizing `FluxTransformer2DModel` and `FluxPipeline`. Solver adjustments and parameter customization are incorporated for enhanced image quality.

**Duke's Code**
- Backend endpoints for image retrieval and metadata align with Duke's `Streamlit` interface, supporting dynamic galleries and frontend interactions for user-generated prompts.

## Key Practices
1. **Async Operations**:
- FastAPI endpoints are asynchronous, ensuring non-blocking task management and communication with external services.
2. **Docker Compatibility**:
- Backend services deploy seamlessly in Docker containers, consistent with Spencer's design philosophy.
3. **Parameter Customization**:
- Parameters for generation mirror Moon's experiments for consistency and reproducibility across services.

## Integration Notes

- **Database Storage**:
  - Future implementations may include storing metadata for generated images, but the DB will remain internal and never exposed to the public API.
- **gRPC Support**:
  - This API can interoperate with existing gRPC services (e.g., `FluxImageServicer`) for advanced image processing and serialization.
- **Frontend Communication**:
  - The endpoints are designed to align with **Streamlit** components for seamless integration with gallery and generation pages.

## Future Enhancements

1. **Advanced Styling Options**:
- Allow users to specify complex styles using multi-select or sliders in the frontend.

2. **Interactive Chat Generation**:
- Enable dynamic conversations with the AI to refine prompts iteratively.
   
3. **Inappropriate Content Filtering**:
- Implement content safety checks before delivering the image to users.

4. **WebSocket Support**:
- For real-time updates on generation progress.

5. **Art Style Selection**:
  - Allow predefined art styles inspired by Moon's customizations.
6. **Dynamic Galleries**:
- Extend Duke's gallery functionality to support filtering by style and date.

## Example Workflow

1. **User Interaction**:
  - A user sends a prompt to `/v1/start-generation` with parameters like width, height, and style.
2. **Task Progress**:
  - The frontend polls `/v1/check-status/{task_id}` to track progress.
3. **Image Display**:
  - The image is retrieved from `/v1/get-image/{task_id}` and showcased in Duke's gallery.