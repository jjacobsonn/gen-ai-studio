# Research FastAPI-Based AI Image Processing and Deployment

## Minimum Viable Product (MVP)

### Objective
Develop a backend service using FastAPI that:
1. Accepts requests for an image (or generates a random placeholder).
2. Returns the image either as a file or bit stream for efficient data transfer.
3. Implements asynchronous Python with GPU acceleration to ensure scalability and performance.

### Features

1. **Backend Endpoint**:
   - Create a FastAPI endpoint to handle `GET` requests for images.
   - Serve either preloaded images or generate placeholder images dynamically.

2. **Async Image Handling**:
   - Leverage asynchronous Python for request handling.
   - Explore alternatives to file downloads by streaming image bits for better performance.

3. **Image Generation**:
   - Integrate with the `diffusers` library for AI-generated images.
   - Add a websocket or polling mechanism for real-time generation updates.

4. **Containerization**:
   - Deploy the backend using Docker for portability.
   - Test both single and multi-container setups for GPU compatibility and performance.

---

## Implementation Considerations

- **FastAPI Image Handling**:
  - Evaluate FastAPI's capability to process image data as a byte stream instead of requiring full file downloads.
  - Optimize API response time and memory usage.

- **Async/GPU Challenges**:
  - Ensure smooth integration of asynchronous Python with the `diffusers` library.
  - Assess potential performance bottlenecks in GPU usage within Docker containers.

- **Modularity**:
  - Define whether a single Docker container suffices for the backend or if multi-container architecture is required for scalability.

### Deliverables

1. A functional FastAPI backend capable of generating and serving images.
2. Dockerized application, tested for GPU compatibility.
3. Documentation of the API design, container architecture, and identified performance bottlenecks.

---

## Research

### Core Concepts

#### 1. FastAPI WebSockets Documentation
- **Link**: [FastAPI WebSockets Reference](https://fastapi.tiangolo.com/reference/websockets/?h=websockets#fastapi.websockets.WebSocketState.RESPONSE)  
- **Overview**: Detailed guide on using WebSockets in FastAPI, covering lifecycle management, message handling, and state transitions.  
- **Relevance**: Essential for implementing real-time updates in the MVP using WebSockets and asynchronous programming.  
- **Considerations**: Focuses on foundational usage; requires practical integration with `diffusers` and image streaming for project alignment.  

#### 2. FastAPI StreamingResponse & Custom Responses
- **Link**: [FastAPI Custom Responses](https://fastapi.tiangolo.com/advanced/custom-response/?h=streamingresponse#additional-documentation)  
- **Overview**: Demonstrates advanced response techniques in FastAPI, including StreamingResponse for efficient file-like object handling and FileResponse for serving static files.  
- **Relevance**: Key to optimizing the backend for streaming AI-generated images and integrating with asynchronous workflows.  
- **Considerations**: Useful for implementing scalable image generation pipelines; combining with WebSocket support may enhance real-time updates.  

#### 3. AsyncIO Basics
- **Link**: [AsyncIO — Asynchronous I/O](https://docs.python.org/3/library/asyncio.html)  
- **Overview**: Provides foundational knowledge on writing concurrent code in Python using the `async/await` syntax, including examples for coroutines, event loops, and tasks.  
- **Relevance**: Essential for implementing asynchronous operations in FastAPI, particularly for tasks like streaming data and managing non-blocking requests.  
- **Considerations**: Focus on integrating AsyncIO's high-level APIs with FastAPI to enhance performance and scalability in I/O-bound workloads.  

#### 4. How to Use FastAPI: A Detailed Python Tutorial
- **Link**: [How to Use FastAPI: A Detailed Python Tutorial](https://youtu.be/SORiTsvnU28?si=VP9rbjSwOloCIBKX)  
- **Overview**: A tutorial covering FastAPI's key features, from setting up endpoints to understanding dependency injection and async capabilities.  
- **Relevance**: Provides foundational knowledge for building scalable FastAPI applications and handling async requests effectively.  
- **Considerations**: Useful for understanding FastAPI basics before diving into more advanced topics like WebSockets and streaming responses.  

#### 5. Asyncio in Python - Full Tutorial
- **Link**: [Asyncio in Python - Full Tutorial](https://youtu.be/Qb9s3UiMSTA?si=A_sTAF7mrq2L6PzA)  
- **Overview**: A explanation of Python’s `asyncio` library, covering coroutines, tasks, event loops, and async programming patterns.  
- **Relevance**: Essential for mastering asynchronous workflows in FastAPI, particularly for real-time updates and handling high I/O workloads.  
- **Considerations**: Focuses on practical examples that can be directly applied to asynchronous image streaming and task management.  

#### 6. How FastAPI Handles Requests Behind the Scenes
- **Link**: [How FastAPI Handles Requests Behind the Scenes](https://youtu.be/tGD3653BrZ8?si=Epkvz_CcE-0P1WmL)  
- **Overview**: Explores the inner workings of FastAPI’s request handling, including routing, dependency injection, and ASGI integration.  
- **Relevance**: Provides valuable insights into optimizing request handling for streaming responses and async operations.  
- **Considerations**: Helps understand FastAPI’s architecture to better leverage its performance capabilities for the project’s backend design.  

---

## Useful GitHub Repositories

### General Docker Research

#### 1. docker-pytorch
- **Link**: [docker-pytorch](https://github.com/anibali/docker-pytorch)  
- **Overview**: A collection of prebuilt Docker images for PyTorch with optional CUDA support, enabling GPU-accelerated AI tasks with compatibility for various PyTorch versions.  
- **Relevance**: Demonstrates foundational GPU-accelerated AI workload setups and Docker best practices.  
- **Considerations**: General-purpose; requires modifications for FastAPI and Diffusers integration.  

#### 2. GPU-Docker-Deployment-Text-Summarization
- **Link**: [GPU-Docker-Deployment-Text-Summarization](https://github.com/DARK-art108/GPU-Docker-Deployment-Text-Summarization)  
- **Overview**: A Dockerized application for text summarization tasks using Nvidia GPUs, with configurations for CUDA, Nvidia runtime, and REST API endpoints.  
- **Relevance**: Highlights efficient GPU utilization and deployment strategies.  
- **Considerations**: Focused on NLP, requiring adaptation for image processing and Diffusers.  

#### 3. stable-diffusion-nvidia-docker
- **Link**: [stable-diffusion-nvidia-docker](https://github.com/NickLucche/stable-diffusion-nvidia-docker)  
- **Overview**: A Dockerized setup for Stable Diffusion with multi-GPU support and Gradio-based UI.  
- **Relevance**: Provides a GPU-accelerated image generation pipeline and multi-container configurations.  
- **Considerations**: Gradio UI may require replacement with FastAPI for alignment with the project’s backend.  

#### FastAPI Integration Research

#### 1. fastapi-ai-template
- **Link**: [fastapi-ai-template](https://github.com/enriquecatala/fastapi-ai-template)  
- **Overview**: A template for deploying AI models with FastAPI, supporting Docker Compose and AI frameworks like spaCy and Hugging Face.  
- **Relevance**: Offers a structured FastAPI setup compatible with Docker, ideal for backend service development.  
- **Considerations**: Requires integration with Diffusers and specific image-processing logic.  

#### 2. docling-api
- **Link**: [docling-api](https://github.com/drmingler/docling-api)  
- **Overview**: A scalable FastAPI backend for document conversion tasks using Celery and Redis.  
- **Relevance**: Provides insights into managing asynchronous tasks and GPU-enabled Docker setups.  
- **Considerations**: Requires significant modifications for image generation tasks.  

#### 3. ifsguid-backend
- **Link**: [ifsguid-backend](https://github.com/agn-7/ifsguid-backend)  
- **Overview**: An async FastAPI-based application with Docker and PostgreSQL, built for handling text data efficiently.  
- **Relevance**: Demonstrates FastAPI’s asynchronous capabilities and Docker integration.  
- **Considerations**: Focused on text-based operations; needs GPU and image generation adaptations.  

#### Focused on AI and Image Generation

#### 1. docker-diffusers-api
- **Link**: [docker-diffusers-api](https://github.com/kiri-art/docker-diffusers-api)  
- **Overview**: A Dockerized REST API for Stable Diffusion using the Diffusers library, supporting text-to-image and inpainting tasks.  
- **Relevance**: Directly aligns with the project’s image generation requirements, leveraging Diffusers and Docker.  
- **Considerations**: General-purpose Stable Diffusion; may need endpoint customization for real-time updates.  

#### 2. stable-diffusion-API
- **Link**: [stable-diffusion-API](https://github.com/rapidrabbit76/stable-diffusion-API)  
- **Overview**: An unofficial FastAPI-based implementation of Stable Diffusion, supporting GPU acceleration and advanced features like negative prompts.  
- **Relevance**: Provides clear examples of FastAPI and Diffusers integration for image generation.  
- **Considerations**: Dependencies may need updates for compatibility with the latest libraries.  

---

## Architecture

### System Overview
The AI Paint MVP backend processes user requests for image generation or retrieval using FastAPI. It leverages the Diffusers library for AI-based image generation and supports streaming responses to optimize client-side data handling. The backend is designed for scalability, portability, and GPU acceleration, containerized using Docker.

### System Design

#### 1. Frontend-Backend Interaction
- **Client**: Makes API requests for images.
- **Backend**: Handles the request asynchronously, generates or retrieves images, and streams the response.

#### 2. Core Components
- **FastAPI Server**:
    - `/generate-image`: Endpoint for generating and streaming AI-generated images.
    - `/get-image`: Endpoint for retrieving a random image from the server.
- **Diffusers Library**:
    - Performs AI-based image generation.
- **WebSockets (Future Feature)**:
    - Streams real-time updates on image generation progress.
- **StreamingResponse**:
    - Streams image data as a byte stream for efficient transfer.

#### 3. Deployment
- Dockerized backend using GPU-enabled containers for Diffusers library compatibility.
- Single-container for MVP; multi-container architecture (backend + GPU driver) for scalability.

#### 4. Data Flow
- Client sends a request to FastAPI.
- Backend processes request asynchronously.
- If image generation is requested, the Diffusers library generates the image.
- The response is streamed back as a byte stream.

### High-Level Diagram

Below is a high-level architecture diagram illustrating the system's components and data flow. It highlights the interactions between the client, FastAPI backend, image retrieval, AI image generation, and Dockerized deployment.

<div align="center">
    <img src="images/HL-Diagram.png" alt="High-Level Diagram" width="600">
</div>

You can access the original LucidChart document: [here](https://lucid.app/lucidchart/af1b2ebd-bcae-4f97-a187-0db43988c04c/edit?viewport_loc=-664%2C64%2C2500%2C1238%2C0_0&invitationId=inv_43274508-3579-4b3f-b24a-f3311b3837d1).

---