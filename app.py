import streamlit as st
from modules.file_handler import extract_text
from modules.summarizer import generate_summary, generate_email
from modules.email_sender import send_email

from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
EMAIL_USER = os.getenv("EMAIL_USER")  # Verified SendGrid sender

st.set_page_config(page_title="Agentic AI Document Summarizer", layout="centered")
st.title("Agentic AI Document Summarizer")

# Upload document (added OCR-compatible image formats)
uploaded_file = st.file_uploader(
    "Upload your document",
    type=["pdf", "docx", "txt", "png", "jpg", "jpeg"]
)

if uploaded_file:
    st.success("File uploaded successfully!")

    # Extract text (OCR-supported)
    raw_text = extract_text(uploaded_file)

    # Show extracted text for verification
    with st.expander("Show Extracted Text"):
        st.text_area("Full Document Text", raw_text, height=300)

    # Choose output type
    mode = st.radio("Choose output type:", ["Summary", "Email Draft"])

    if st.button("Generate"):
        if not raw_text.strip():
            st.warning("No text could be extracted from the document.")
        else:
            with st.spinner("Generating output..."):
                if mode == "Summary":
                    st.session_state.output = generate_summary(raw_text)
                else:
                    st.session_state.output = generate_email(
                        document_text=raw_text,
                        recipient="Recipient",
                        sender="Your Name"
                    )

# Editable output
if "output" in st.session_state:
    st.subheader("Editable Output")
    edited_output = st.text_area("Edit before sending:", st.session_state.output, height=250)

    # Send section
    st.subheader("Send Edited Email")
    to_email = st.text_input("Recipient Email")

    if st.button("Send Edited Email"):
        if to_email.strip():
            subject = "AI Generated Output"  # You can customize or auto-generate
            result = send_email(
                subject=subject,
                body=edited_output,
                to_email=to_email
            )
            st.info(result)
        else:
            st.warning("Please enter recipient email.")
