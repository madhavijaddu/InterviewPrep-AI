import pymupdf


def extract_resume_text(pdf_bytes):

    text = ""

    with pymupdf.open(
        stream=pdf_bytes,
        filetype="pdf"
    ) as document:

        for page in document:
            text += page.get_text() + "\n"

    return text.strip()