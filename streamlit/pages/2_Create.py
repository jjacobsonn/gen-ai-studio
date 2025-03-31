import streamlit as st
import requests
import base64
from io import BytesIO

# FastAPI backend URL
API_URL = "http://127.0.0.1:8000/generate-image"

st.markdown("<h1>🖌️ Create Your Own Image</h1>", unsafe_allow_html=True)

# Store chat history (prompts + images)
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Wrap the entire page layout in a container
with st.container():
    input_col, button_col = st.columns([4, 1])
    with input_col:
        prompt = st.text_input(" ", placeholder="Type your image description here...", label_visibility="collapsed", max_chars=100)

    with button_col:
        generate_button = st.button("Generate Image")

    # Generate image when the button is clicked
    if generate_button:
        if prompt:
            with st.spinner("Generating image... Please wait."):
                response = requests.post(API_URL, json={"prompt": prompt})

            if response.status_code == 200:
                data = response.json()
                image_data = base64.b64decode(data["image_data"])

                # Append to session state history
                st.session_state.chat_history.append({"prompt": prompt, "image": image_data})
            else:
                st.error(f"❌ Error: {response.status_code} - {response.text}")
        else:
            st.warning("⚠️ Please enter a prompt before generating an image.")

    st.write("---")

    st.markdown("<h3>📜 Generation History</h3>", unsafe_allow_html=True)

    if st.session_state.chat_history:
        grid_size = 2
        cols = st.columns([1, 1])

        for index, entry in enumerate(reversed(st.session_state.chat_history)):  # Show newest first
            col_index = index % grid_size  # Ensure the images always fit into the two-column layout
            with cols[col_index]:
                with st.container():
                    st.markdown(f"**🗣️ Prompt:** *{entry['prompt']}*")
                    st.image(BytesIO(entry["image"]), caption="🎨 Generated Image", width=280)
                    st.write("")