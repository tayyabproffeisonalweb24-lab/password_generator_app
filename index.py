import streamlit as st
import random
import string

st.set_page_config(
    page_title="Password Generator",
    page_icon="🔐"
)

st.title("🔐 Password Generator")
st.write("Create a strong and secure password.")

length = st.slider(
    "Password Length",
    6,
    50,
    16
)

include_numbers = st.checkbox("Include Numbers", True)
include_symbols = st.checkbox("Include Symbols", True)

if st.button("🔑 Generate Password"):

    characters = string.ascii_letters

    if include_numbers:
        characters += string.digits

    if include_symbols:
        characters += string.punctuation

    password = "".join(
        random.choice(characters)
        for _ in range(length)
    )

    st.code(password)

    st.success("Strong password generated successfully!")