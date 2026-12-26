import streamlit as st
from google import genai
from google.genai import types

st.title("Receipt App")
uploaded_file = st.file_uploader("Choose a receipt", type=["png", "jpg", "jpeg", "webp"])
prompt = st.text_input("Enter prompt:")

if uploaded_file and prompt:
    client = genai.Client(api_key="YOUR_API_KEY")  # Behtar hai st.secrets ya env var use karein
    bytes_data = uploaded_file.getvalue()
    mime_type = uploaded_file.type or "image/jpeg"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            types.Part.from_bytes(data=bytes_data, mime_type=mime_type),
            prompt,
        ],
    )
    st.write(response.text)
  
