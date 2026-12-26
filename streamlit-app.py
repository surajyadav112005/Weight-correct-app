from google import genai
import streamlit as st
st.title('Receipt App')
uploaded_file = st.file_uploader('Choose a file')
client=genai.Client(api_key="AQ.Ab8RN6KpxwSabJWdy6dl0VHrJArdiCnznQUSJJH5Mg-Xa8nVHw")
prompt=st.text_input('Enter prompt:')
if uploaded_file and prompt:
  bytes_data=uploaded_file.getvalue() 
  response = client.models.generate_content(model='gemini-1.5-flash;contents=[bytes_data,prompt])
