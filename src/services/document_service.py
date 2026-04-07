from pypdf import PdfReader
from io import BytesIO


class DocumentService:
    def extract_text(self, file_content: bytes) -> str:
        reader = PdfReader(BytesIO(file_content))
        return "".join(page.extract_text() or "" for page in reader.pages)
