"""PDF text extraction service."""

import io
from PyPDF2 import PdfReader
from app.core.exceptions import PDFParsingError
from app.core.logging import get_logger

logger = get_logger(__name__)


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extract and clean text content from a PDF file."""
    try:
        reader = PdfReader(io.BytesIO(file_bytes))
        pages = []
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                pages.append(text.strip())
        full_text = "\n\n".join(pages)
        if not full_text.strip():
            raise PDFParsingError()
        logger.info("PDF parsed successfully", extra={"pages": len(reader.pages), "chars": len(full_text)})
        return full_text
    except PDFParsingError:
        raise
    except Exception as e:
        logger.error("PDF parsing failed: %s", str(e))
        raise PDFParsingError()
