from google import genai
import streamlit as st
st.title('Receipt App')
uploaded_file = st.file_uploader('Choose a file')
genai.Client(api_key="AQ.Ab8RN6KpxwSabJWdy6dl0VHrJArdiCnznQUSJJH5Mg-Xa8nVHw")
prompt=st.text_input('Enter prompt:'), and on the next line: 
if uploaded_file and prompt:
