import io
import docx
from PyPDF2 import PdfReader
from pdf2image import convert_from_bytes
from PIL import Image
import pytesseract

def extract_text(uploaded_file):
    """
    Extract text from txt, pdf, docx, or scanned PDFs/images using OCR.
    """
    text = ""
    filename = uploaded_file.name.lower()

    # TXT
    if uploaded_file.type == "text/plain":
        text = uploaded_file.read().decode("utf-8")

    # DOCX
    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc = docx.Document(uploaded_file)
        for para in doc.paragraphs:
            text += para.text + "\n"

    # PDF
    elif uploaded_file.type == "application/pdf":
        # Try extracting text normally
        pdf_reader = PdfReader(uploaded_file)
        for page in pdf_reader.pages:
            text += page.extract_text() or ""

        # If no text, use OCR
        if not text.strip():
            uploaded_file.seek(0)  # Reset file pointer
            images = convert_from_bytes(uploaded_file.read())
            for img in images:
                text += pytesseract.image_to_string(img) + "\n"

    # Images
    elif uploaded_file.type.startswith("image/"):
        img = Image.open(uploaded_file)
        text = pytesseract.image_to_string(img)

    else:
        text = "Unsupported file format."

    return text.strip()
