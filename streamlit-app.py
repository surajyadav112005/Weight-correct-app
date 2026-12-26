if uploaded_file and prompt:
    os.environ["GEMINI_API_KEY"] = st.secrets["api_key"]
    client = genai.Client()

    bytes_data = uploaded_file.getvalue()
    mime_type = uploaded_file.type or "image/jpeg"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            types.Part.from_bytes(
                data=bytes_data, mime_type=mime_type
            ),
            prompt,
        ],
    )
    st.write(response.text)
    
