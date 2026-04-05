import pdfplumber

def extract_text(file_path: str) -> str:
    """
    Extract text from PDF using pdfplumber
    """
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return text