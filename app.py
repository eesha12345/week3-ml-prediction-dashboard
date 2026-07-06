import streamlit as st

st.title("My ML Prediction Dashboard")

st.write("🎉 Streamlit is working!")

name = st.text_input("Enter your name")

if st.button("Click Me"):
    st.success("Hello, " + name + "!")
