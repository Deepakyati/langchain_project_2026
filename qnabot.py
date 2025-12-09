from dotenv import load_dotenv
load_dotenv()
from google import genai

import streamlit as st
import os

try:
    client = genai.Client()
except Exception as e:
    st.error(f"Error initializing Gemini client: {e}")
    st.stop()
    
# 2. Define the model name as a string constant
GEMINI_MODEL = "gemini-2.5-flash"


def get_gemini_response(question):
    """Generates content using the configured Gemini client."""
    # 3. Use the client object to call the API, passing the model name as a string
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=question
    )
    return response.text

#initialize streamlit app

st.set_page_config(page_title="Q&A with Gemini")

st.header("Gemini LLM application")

input_question=st.text_input("input", key="input")

#when submit is clicked
submit=st.button("Submit")

if submit:
    response=get_gemini_response(input_question)
    st.subheader("Response from Gemini LLM")
    st.write(response)








