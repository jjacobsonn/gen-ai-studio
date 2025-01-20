from PIL import Image
import streamlit as st

#Top of the Tab
st.set_page_config(page_title="AI-Paint", page_icon="##", layout="wide")

st.sidebar.success("Select a page above")

#Labeling Images
img_house = Image.open("images/house.jpg")
img_Michelangelo = Image.open("images/Michelangelo.png")
img_Original = Image.open("images/The-Last-Supper.jpg")
img_AI = Image.open("images/supper-sideways.png")

#Header & first Painting
with st.container():
    st.title("AI-Paint")
    st.write("Combining The Tech of Today, With the Art of History")
    st.image(img_house)
    st.write("*Made with AI-Paint")

#Mini Description and Painting 2
with st.container():
    st.write("---")
    left_column, right_column = st.columns(2)
    with left_column:
        st.subheader("What is AI-Paint?")
        st.write("AI-Paint is an AI Model trained to be a professional painter in the themes ad eras of the most famous artists of all time.")

    with right_column:
        st.image(img_Michelangelo)
        st.write("*Made with AI-Paint to Resemble Michelangelo Paintings")

#Comparison of AI-Paint and the Inspiration
with st.container ():
    st.title("Original")
    st.image(img_Original, use_container_width=True)
#I dont know if I like the Gap or Not st.write("###")
    st.title("AI-Paint Rendition")
    st.image(img_AI, use_container_width=True)

#THIS DOESNT MATTER 
