import streamlit as st
import sys
import os

# Add the root directory to sys.path to fix ModuleNotFoundError
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app.core.rag_pipeline import ask_question, process_document
from app.core.pdf_reader import extract_text_from_pdf

st.set_page_config(
    page_title="AI knowledge Assistant",
    page_icon=":sparkles:", layout="wide"
)

st.title("AI knowledge Assistant")

uploaded_file = st.file_uploader(
    "Upload a file", type=["pdf"]
    
)
if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")
    
    text = extract_text_from_pdf(uploaded_file)
    
    with st.spinner("Processing document..."):
        process_document(text)

    st.subheader("Extracted Text")

    st.text_area("Extracted Text", text, height=300)
    
    
question = st.text_input(
    "Ask a question"
)
if question:

    answer = ask_question(
        question
    )

    st.subheader("Answer")

    st.write(answer)

    