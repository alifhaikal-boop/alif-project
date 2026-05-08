import streamlit as st

st.title("My First GitHub App")
st.write("App ini diupload dari GitHub!")

name = st.text_input("Enter your name")
if st.button("Submit"):
    st.success(f"Hello {name}!")