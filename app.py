import streamlit as st

st.set_page_config(page_title="AI Playground", page_icon="", layout="centered")

st.title(" AI Playground")
st.write("Welcome! This is an interactive UI app built with **Streamlit + Docker + EC2** ")

# Input section
name = st.text_input("Enter your name:")
age = st.slider("Select your age:", 10, 80, 25)
mood = st.selectbox("How are you feeling today?", [" Happy", " Neutral", " Sad", " Confident"])

# Respond interactively
if name:
    st.markdown("---")
    st.subheader(f" Hello, {name}!")
    st.write(f"Youre {age} years young and feeling {mood}.")
    st.write("Heres a message for you:")

    if "Happy" in mood:
        st.success("Keep smiling and spread the positivity! ")
    elif "Neutral" in mood:
        st.info("Take a deep breath  good things are coming. ")
    elif "Sad" in mood:
        st.warning("Remember: every storm runs out of rain  You got this!")
    elif "Confident" in mood:
        st.balloons()
        st.success("Youre unstoppable today! ")

st.markdown("---")
st.caption("Built with  using Streamlit")
