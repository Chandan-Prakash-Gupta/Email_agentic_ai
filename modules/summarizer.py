import os
from google import genai
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

def generate_summary(text: str) -> str:
    """
    Generate a concise summary (5–8 sentences) of the extracted text.
    """
    text = text.strip()
    if not text:
        return "No text could be extracted from the document."

    prompt = f"""
Summarize the following document in a professional email format. 
Keep it clear and concise (5–8 sentences). 
Sender name: Chandan Prakash Gupta.

Document text:
{text}
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text.strip()
    except Exception as e:
        return f"Error generating summary: {str(e)}"


def generate_email(document_text: str, recipient: str, sender: str) -> str:
    """
    Generate a professional email draft from the document text.
    """
    document_text = document_text.strip()
    if not document_text:
        return "No text could be extracted from the document."

    prompt = f"""
Write a professional email from {sender} to {recipient}, summarizing 
the key points of the following document. Keep the email polite, clear, and well-structured. 
Sender name: Chandan Prakash Gupta.

Document text:
{document_text}
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text.strip()
    except Exception as e:
        return f"Error generating email draft: {str(e)}"
