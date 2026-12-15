import streamlit as st

st.title("My First AI Web App 🚀")

user_text = st.text_input("Enter your essay or sentence:")

if st.button("Analyze Text"):
    word_count = len(user_text.split())
    st.success(f"Your text contains {word_count} word(s)!")
    st.balloons()
