from pypdf import PdfReader
from io import BytesIO

def extract_resume_text(pdf_bytes):
    reader = PdfReader(BytesIO(pdf_bytes))
    text = ""

    for page in reader.pages:
        text += (page.extract_text() or "") + "\n"

    return text.strip()