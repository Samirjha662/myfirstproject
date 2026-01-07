import streamlit as st
import os
from PyPDF2 import PdfReader

# ---------- Page Config ----------
st.set_page_config(
    page_title="Intelligent PDF Assistant",
    page_icon="📘",
    layout="wide"
)

# ---------- Title ----------
st.title("📘 Intelligent Book / PDF Summarizer & Q&A Generator")
st.markdown("Upload a PDF to generate summaries, questions, and answers intelligently.")

# ---------- File Upload ----------
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

if uploaded_file:
    st.success("PDF uploaded successfully!")

    # Extract text
    with st.spinner("Extracting text from PDF..."):
        pdf_text = extract_text(uploaded_file)

    # ---------- Buttons ----------
    col1, col2 = st.columns(2)

    with col1:
        if st.button("🧠 Generate Summary"):
            st.subheader("📌 Summary")
            # Placeholder for ML model
            st.info("Summary will appear here (connect NLP model)")

    with col2:
        if st.button("❓ Generate Questions"):
            st.subheader("📝 Generated Questions")
            # Placeholder for ML model
            st.info("Questions will appear here (connect NLP model)")

    # ---------- Q&A Section ----------
    st.divider()
    st.subheader("💬 Ask Questions from PDF")

    user_question = st.text_input("Type your question here")

    if st.button("Ask"):
        if user_question.strip() != "":
            st.subheader("✅ Answer")
            # Placeholder for QA model
            st.info("Answer will appear here (connect QA model)")
        else:
            st.warning("Please enter a question.")
