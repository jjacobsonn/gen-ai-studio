import streamlit as st
import requests
from PIL import Image
from io import BytesIO
import time
import os

# Backend URL
BACKEND_URL = "http://127.0.0.1:8000"

# Load Custom CSS
def load_css(file_path):
    with open(file_path, "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Load the CSS file
css_file_path = os.path.join(os.path.dirname(__file__), "styles.css")
if os.path.exists(css_file_path):
    load_css(css_file_path)

# App Title
st.markdown("<h1 class='title'>🎨 AI Paint: Chat with Your Image Generator</h1>", unsafe_allow_html=True)

# Initialize Chat History
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []

# Function to fetch generated image
def fetch_generated_image(prompt, placeholder_idx):
    try:
        response = requests.post(f"{BACKEND_URL}/start-generation", json={"prompt": prompt})
        response.raise_for_status()
        task_id = response.json()["task_id"]

        # Polling for completion
        progress = 0
        while progress < 100:
            time.sleep(2)
            status_response = requests.get(f"{BACKEND_URL}/check-status/{task_id}")
            status_response.raise_for_status()
            progress = status_response.json()["progress"]

        # Fetch the result
        image_response = requests.get(f"{BACKEND_URL}/get-result/{task_id}")
        image_response.raise_for_status()
        image = Image.open(BytesIO(image_response.content))

        # Replace placeholder with the actual image
        st.session_state["chat_history"][placeholder_idx] = {"role": "image", "content": image}
    except Exception as e:
        st.session_state["chat_history"][placeholder_idx] = {"role": "assistant", "content": f"Error: {e}"}

# User Input Box with Placeholder
user_input = st.text_input("Type a creative prompt to generate your image:", placeholder="e.g., 'A sunset over the mountains with clouds'")

# Process User Input and Add Placeholder
if user_input:
    st.session_state["chat_history"].append({"role": "user", "content": user_input})
    st.session_state["chat_history"].append({"role": "assistant", "content": "Generating your image..."})

    placeholder_idx = len(st.session_state["chat_history"]) - 1
    # Fetch Image in Background
    fetch_generated_image(user_input, placeholder_idx)

# Display Chat History
chat_box = st.container()
with chat_box:
    for message in st.session_state["chat_history"]:
        if message["role"] == "user":
            st.markdown(f"<div class='user-message'>{message['content']}</div>", unsafe_allow_html=True)
        elif message["role"] == "assistant":
            st.markdown(f"<div class='assistant-message'>{message['content']}</div>", unsafe_allow_html=True)
        elif message["role"] == "image":
            st.image(message["content"], caption="Generated Image", use_column_width=True)
            # Convert to Black-and-White Button
            if st.button("Convert to Black-and-White", key=f"bw_{time.time()}"):
                buffer = BytesIO()
                message["content"].save(buffer, format="PNG")
                buffer.seek(0)
                response = requests.post(
                    f"{BACKEND_URL}/convert-to-bw",
                    files={"file": ("image.png", buffer, "image/png")},
                    data={"pixel_size": 5}
                )
                bw_image = Image.open(BytesIO(response.content))
                st.image(bw_image, caption="Black-and-White Image", use_column_width=True)
