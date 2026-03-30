from pypdf import PdfReader
from io import BytesIO

def extract_text(file_content: bytes):
    reader = PdfReader(BytesIO(file_content))
    return "".join(page.extract_text() or "" for page in reader.pages)