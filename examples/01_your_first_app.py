import streamlit as st

st.title("Topic 1 Challenge")

if "clicks" not in st.session_state:
    st.session_state.clicks = 0

user_text = st.text_input("Enter a message")

if st.button("Submit"):
    st.session_state.clicks += 1

st.write("Current input:", user_text)
st.write("Button clicks:", st.session_state.clicks)
