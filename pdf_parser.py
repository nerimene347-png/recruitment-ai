"""PDF to text extraction with PyMuPDF."""
import pymupdf


def extract_text_from_pdf(path: str) -> str:
    """Return the text of a PDF file.

    Raises:
        ValueError: if the file cannot be read or contains almost no text
        (for example a scanned PDF without a text layer).
    """
    try:
        with pymupdf.open(path) as doc:
            text = "\n".join(page.get_text() for page in doc).strip()
    except Exception as exc:
        raise ValueError(f"Unreadable PDF: {exc}") from exc

    if len(text) < 50:
        raise ValueError(
            "The PDF contains almost no text (scanned document?). Please provide a text-based PDF."
        )
    return text