import streamlit as st
import requests
from PIL import Image
from io import BytesIO
import time

BACKEND_URL = "http://127.0.0.1:8000"

st.title("AI Paint: Real-Time Image Generator")

# Input for the prompt
prompt = st.text_input("Enter your prompt:", "A vibrant graffiti-style street art piece of a phoenix rising from flames")

# Generate Image
if st.button("Generate Image"):
    # Show a single message with a spinner
    with st.spinner("Generating your image, please wait..."):
        try:
            # Start generation
            response = requests.post(f"{BACKEND_URL}/start-generation", json={"prompt": prompt})
            response.raise_for_status()
            task_id = response.json()["task_id"]

            # Poll for completion
            progress = 0
            while progress < 100:
                time.sleep(2)  # Check every 2 seconds
                status_response = requests.get(f"{BACKEND_URL}/check-status/{task_id}")
                status_response.raise_for_status()
                status_data = status_response.json()
                progress = status_data["progress"]

            # Fetch and display the result
            image_response = requests.get(f"{BACKEND_URL}/get-result/{task_id}")
            image_response.raise_for_status()
            image = Image.open(BytesIO(image_response.content))
            st.image(image, caption="Generated Image", use_container_width=True)

            # Save image to session state
            st.session_state["last_image"] = image

        except requests.exceptions.RequestException as e:
            st.error(f"Error: {e}")

# Convert to black-and-white
if "last_image" in st.session_state:
    if st.button("Convert to Black-and-White"):
        with st.spinner("Converting to black-and-white..."):
            try:
                # Prepare the image for conversion
                buffer = BytesIO()
                st.session_state["last_image"].save(buffer, format="PNG")
                buffer.seek(0)

                # Send image to the backend
                response = requests.post(
                    f"{BACKEND_URL}/convert-to-bw",
                    files={"file": ("image.png", buffer, "image/png")},
                    data={"pixel_size": 5}
                )
                response.raise_for_status()

                # Display the converted image
                bw_image = Image.open(BytesIO(response.content))
                st.image(bw_image, caption="Black-and-White Image", use_container_width=True)

            except requests.exceptions.RequestException as e:
                st.error(f"Error: {e}")
