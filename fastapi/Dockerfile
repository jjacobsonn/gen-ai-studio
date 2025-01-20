# NOTE: This Dockerfile is a placeholder.
# It will be replaced by the final version created by Mike.
# This placeholder is intended for local development and testing purposes only.

# Use the official FastAPI base image with Python 3.10
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy requirements file into the image
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY . .

# Expose the application port (default FastAPI port is 8000)
EXPOSE 8000

# Command to run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
