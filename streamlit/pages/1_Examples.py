from PIL import Image
import streamlit as st

st.title("Examples")

#Photo Labels 
stock1 = Image.open("images/Stock1.jpg")
stock2 = Image.open("images/Stock2.jpg")
stock3 = Image.open("images/Stock3.jpg")

with st.container():
    left_column, right_column = st.columns(2)
    with left_column: 
        st.subheader("Prompt:")
        st.write("askdfj aksdjf ejakre id wjiqwjf yaawefej eiia fd fewer")

    with right_column:
        st.image(stock1)
        st.write("this is just for test")

with st.container():
    left_column, right_column = st.columns(2)

    with right_column:
        st.image(stock2)
        st.write("this is just for test")        

    with left_column: 
        st.subheader("Prompt:")
        st.write("askdfj aksdjf ejakre id wjiqwjf yaawefej eiia fd fewer")

with st.container():
    left_column, right_column = st.columns(2)
    with left_column: 
        st.subheader("Prompt:")
        st.write("askdfj aksdjf ejakre id wjiqwjf yaawefej eiia fd fewer")

    with right_column:
        st.image(stock1)
        st.write("this is just for test")