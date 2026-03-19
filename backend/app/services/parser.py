# PDF parser service

import pdfplumber
from fastapi import UploadFile, HTTPException

async def extract_text_from_pdf(file: UploadFile) -> str:
    """Extract text from an uploaded PDF file.

    Args:
        file (UploadFile): The uploaded PDF file.
    Returns:
        str: Combined text from all pages.
    """
    # Basic validation for PDF mime type
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="File must be a PDF")
    try:
        # pdfplumber works with a file-like object; UploadFile.file is a SpooledTemporaryFile
        with pdfplumber.open(file.file) as pdf:
            pages_text = [page.extract_text() or "" for page in pdf.pages]
        return "\n".join(pages_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to extract PDF text")
