from PIL import Image
import streamlit as st
import base64
import io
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


import streamlit as st
from PIL import Image
import base64
import io

# Function to convert image to Base64
def image_to_base64(image):
    buffered = io.BytesIO()
    image.save(buffered, format="JPEG")
    return base64.b64encode(buffered.getvalue()).decode("utf-8")

# Load images
linux1 = Image.open("images/cs_club/linux_poster.webp")
linux2 = Image.open("images/cs_club/linux_poster2.webp")
linux3 = Image.open("images/cs_club/linux_poster3.webp")
linux4 = Image.open("images/cs_club/poster.webp")
linux5 = Image.open("images/cs_club/dark_linux_poster.webp")
linux6 = Image.open("images/cs_club/soviet_linux_poster.webp")
linux7 = Image.open("images/cs_club/psychedelic_willy_poster2.webp")
linux8 = Image.open("images/cs_club/psychedelic_willy_poster3.webp")

with st.container():
    left_column, right_column = st.columns(2)
    with left_column: 
        st.subheader("Prompt:")
        st.write("askdfj aksdjf ejakre id wjiqwjf yaawefej eiia fd fewer")
        st.subheader("Settings:")
        st.write("(Model used)\n\n (Iterations)\n\n (Anything Else)")

    with right_column:
        st.image(linux1)
        st.caption("this is just for test")
        st.download_button("Download Image", data=io.BytesIO(linux1.tobytes()), file_name="linux1.jpg", mime="image/jpeg")

with st.container():
    left_column, right_column = st.columns(2)

    with left_column:
        st.image(linux2)
        st.caption("this is just for test")
        st.download_button("Download Image", data=io.BytesIO(linux2.tobytes()), file_name="linux2.jpg", mime="image/jpeg")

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
        st.image(linux3)
        st.caption("this is just for test")
        st.download_button("Download Image", data=io.BytesIO(linux3.tobytes()), file_name="linux3.jpg", mime="image/jpeg")
"""
# Additional Images
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.header("A cat")
    st.image("https://static.streamlit.io/examples/cat.jpg")
    st.image(linux1)
    st.download_button("Download Image", data=io.BytesIO(linux1.tobytes()), file_name="linux1.jpg", mime="image/jpeg")
    st.image(linux6)
    st.download_button("Download Image", data=io.BytesIO(linux6.tobytes()), file_name="linux6.jpg", mime="image/jpeg")

with col2:
    st.header("A dog")
    st.image("https://static.streamlit.io/examples/dog.jpg")
    st.image(linux2)
    st.download_button("Download Image", data=io.BytesIO(linux2.tobytes()), file_name="linux2.jpg", mime="image/jpeg")
    st.image(linux7)
    st.download_button("Download Image", data=io.BytesIO(linux7.tobytes()), file_name="linux7.jpg", mime="image/jpeg")

with col3:
    st.header("An owl")
    st.image("https://static.streamlit.io/examples/owl.jpg")
    st.image(linux3)
    st.download_button("Download Image", data=io.BytesIO(linux3.tobytes()), file_name="linux3.jpg", mime="image/jpeg")
    st.image(linux8)
    st.download_button("Download Image", data=io.BytesIO(linux8.tobytes()), file_name="linux8.jpg", mime="image/jpeg")

with col4:
    st.header("An owl")
    st.image(linux4)
    st.download_button("Download Image", data=io.BytesIO(linux4.tobytes()), file_name="linux4.jpg", mime="image/jpeg")
    st.image(linux5)
    st.download_button("Download Image", data=io.BytesIO(linux5.tobytes()), file_name="linux5.jpg", mime="image/jpeg")
"""

col1, col2, col3, col4 = st.columns(4) 

with col1:
    st.header("A cat") 
    st.image("https://static.streamlit.io/examples/cat.jpg") 
    st.image(linux1) 
    st.image(linux6) 
with col2: 
    st.header("A dog") 
    st.image("https://static.streamlit.io/examples/dog.jpg") 
    st.image(linux2) 
    st.image(linux7) 
with col3: 
    st.header("An owl") 
    st.image("https://static.streamlit.io/examples/owl.jpg") 
    st.image(linux3) 
    st.image(linux8) 
with col4: 
    st.header("An owl") 
    st.image(linux4) 
    st.image(linux5)