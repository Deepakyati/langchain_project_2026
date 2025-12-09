import streamlit as st
from pypdf2 import PdfReader
from langchain.tetxt_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import FAISSS
from langchain.embeddings import GoogleGenerativeAIEmbeddings
import os
import google.generativeai as genai
from dotenv import load_dotenv
from langchain.chains.question_answering import load_qa_chain
from langchain_GOOGLE_GENAI import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def get_pdf_text(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text