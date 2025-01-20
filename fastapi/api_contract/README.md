
# API Contract for AI Paint Backend

## Overview

This folder defines the **API Contract** for the AI Paint Backend, detailing the core functionalities of the project, such as image generation, task management, and image retrieval. It includes documentation for endpoints, example usage, and guidelines for integration.

## Contents

1. **`api_contract.md`**:
- Detailed documentation of the backend API which includes:
    - **Endpoints** for image generation, task status, image retrieval, and gallery fetching.
    - **Request/Response Formats** with examples.
    - **Error Handling** and **General Practices** for scalable and modular API design.
    - Future enhancements and design notes.
2. **`example_code.py`**:
- Provides a Python script demonstrating how to interact with API contracts.
- Features:
    - Starting an image generation task.
    - Polling task status.
    - Retrieving a generated image.
    - Fetching gallery images.
- The script serves as a starting point for integrating with the rest of the groups API.

## Usage Guide

**API Features**

- Development Base URL: `http://127.0.0.1:8000`
- Production Base URL: `https://example.com`
- Endpoints include:
- `/v1/start-generation` (POST): Initiate image generation.
- `/v1/check-status/{task_id}` (GET): Fetch task progress.
- `/v1/get-image/{task_id}` (GET): Retrieve generated images.
- `/v1/gallery` (GET): View gallery images and metadata.