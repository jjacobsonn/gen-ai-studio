from PIL import Image
import streamlit as st
import base64
from io import BytesIO

# Function to convert an image to a Base64 string (AI)
def image_to_base64(image):
    buffered = BytesIO()
    image.save(buffered, format="JPEG")
    return base64.b64encode(buffered.getvalue()).decode()

st.title("Examples")

# Photo Labels
stock1 = Image.open("images/Stock1.jpg")
stock2 = Image.open("images/Stock2.jpg")
stock3 = Image.open("images/Stock3.jpg")

# Convert the image to Base64
stock1_base64 = image_to_base64(stock1)

html_code = f"""
<style>
    .image-container {{
        display: inline-block;
        border: 10px solid grey;
        border-radius: 20px;
        margin: 10px;
    }}
    img {{
        border-radius: 10px;
    }}
</style>
<div class="image-container">
    <img src="data:image/jpeg;base64,{stock1_base64}" alt="Stock Image" width="300">
</div>
"""

# Render the HTML in Streamlit
st.markdown(html_code, unsafe_allow_html=True)

with st.container():
    left_column, right_column = st.columns(2)
    with left_column: 
        st.subheader("Prompt:")
        st.write("askdfj aksdjf ejakre id wjiqwjf yaawefej eiia fd fewer")
        st.subheader("Settings:")
        st.write("(Model used)\n\n (Iterations)\n\n (Anything Else)")

    with right_column:
        st.image(stock1)
        st.caption("this is just for test")

with st.container():
    left_column, right_column = st.columns(2)

    with left_column:
        st.image(stock2)
        st.caption("this is just for test")        

    with right_column: 
        st.subheader("Prompt:")
        st.write("askdfj aksdjf ejakre id wjiqwjf yaawefej eiia fd fewer")
        st.subheader("Settings:")
        st.write("(Model used)\n\n (Iterations)\n\n (Anything Else)")

with st.container():
    left_column, right_column = st.columns(2)
    with left_column: 
        st.subheader("Prompt:")
        st.write("askdfj aksdjf ejakre id wjiqwjf yaawefej eiia fd fewer")
        st.subheader("Settings:")
        st.write("(Model used)\n\n (Iterations)\n\n (Anything Else)")

    with right_column:
        st.image(stock3)
        st.caption("this is just for test")