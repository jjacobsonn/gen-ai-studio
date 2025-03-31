# `api_contract_v2.md`

## Key Objectives V2

1. **Modularity**: Ensure the backend is cleanly segmented to allow seamless collaboration between services and easy future scaling.

2. **Interoperability**: Maintain compatibility with Spencer’s Docker practices and Moon’s gRPC/protobuf structure.

3. **Security**: Prevent direct database exposure, avoid saving files locally, and align with Traefik's reverse proxy setup.

4. **Scalability**: Allow dynamic dropdowns, real-time updates, and caching to improve responsiveness.

5. **MVP Alignment**: Prioritize endpoints for image generation, metadata storage, and error handling (discussed w/ Duke).

6. **Extensibility**: Groundwork for future features like analytics, WebSocket updates, and advanced metadata filtering.

## Proposed API Contract

1. **API Endpoints**:

    **Image Generation**
    - `POST/Generate`
        - **Description**: Generate an AI-painted image based on user input.
        - **Request Body**: 
            ```json
                    {
                        "prompt": "string",
                        "style": "string",
                        "artist": "string",
                        "width": 1024,
                        "height": 768,
                        "iterations": 1
                    }
            ```
        - **Response**:
            ```json
                    {
                        "id": "string",
                        "status": "Generating",
                        "progress_url": "/status/{id}",
                        "gallery_url": "/gallery/{id}"
                    }
            ```
        - **Notes**:
            - Use Moon’s gRPC serialization for image data.
            - Offload long-running tasks to background workers (e.g., Celery or FastAPI BackgroundTasks).
    
    **Image Status**
    - `GET /status/{id}`
        - **Description**: Get the status of an image generation request.
        - **Response**:
            ```json
                    {
                        "id": "string",
                        "status": "Complete",
                        "result_url": "/results/{id}"
                    }
            ```
    
    **Gallery Metadata**
    - `GET /gallery`
        - **Description**: Fetch a list of generated images with metadata for the gallery.
        - **Query Params**: `artist`, `style`, `date`, `user`, etc.
        - **Response**
            ```json
                    [
                        {
                            "id": "string",
                            "prompt": "string",
                            "style": "string",
                            "artist": "string",
                            "timestamp": "ISO8601",
                            "thumbnail_url": "/thumbnails/{id}"
                        }
                    ]
            ```
    
    **Dynamic Dropdown Options**
    - `GET /dropdowns/{type}`
        - **Description**: Fetch dynamic options for dropdowns (e.g., styles, artists).
        - **Response**:
        ```json
                    ["Baroque", "Impressionism", "Modern"]
        ```

## Database Design

- **Tables**

    1. **Images**:
        - `id` (PK)
        - `prompt`
        - `style`
        - `artist`
        - `width`, `height`
        - `generated_image` (stored as a BLOB or URL reference)
        - `timestamp`
    2. **Dropdown Options**:
        - `type` (e.g., `style`, `artist`)
        - `value`
        - `is_active`

- **Integration**
    - Use Spencer’s Dockerized PostgreSQL or Moon’s protobuf for database interaction.
    - Decouple metadata and image storage to optimize queries.

## Image Handling

- **Moon’s gRPC Protocol**:
    - Use Moon’s `FluxImage` protobuf for transmitting images between services.
    - Integrate `image.proto` into FastAPI using a gRPC-to-FastAPI bridge.
- **Spencer’s Practices**:
    - Ensure Docker containers have GPU access (e.g., NVIDIA drivers for PyTorch models).
    - Keep models lightweight and modular.


Ensure Docker containers have GPU access (e.g., NVIDIA drivers for PyTorch models).
Keep models lightweight and modular.








