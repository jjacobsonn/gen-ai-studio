import streamlit as st
import requests
import base64
from io import BytesIO

# FastAPI backend URL
API_URL = "http://127.0.0.1:8000/generate-image"

st.title("Create Your Own Image")

# User input form
prompt = st.text_input("Enter your prompt for image generation:")

if st.button("Generate Image"):
    if prompt:
        # Send request to FastAPI backend
        response = requests.post(API_URL, json={"prompt": prompt})

        if response.status_code == 200:
            data = response.json()
            image_data = base64.b64decode(data["image_data"])

            # Display the image
            st.image(BytesIO(image_data), caption="Generated Image", use_container_width=True)  # Updated here
        else:
            st.error(f"Error: {response.status_code} - {response.text}")
    else:
        st.warning("Please enter a prompt before generating an image.")