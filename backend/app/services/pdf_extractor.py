"""PDF -> raw script extraction.

Strategy:
  1. Open the PDF with PyMuPDF.
  2. For each page, try selectable text first (`page.get_text`).
  3. Fall back to Tesseract OCR on rendered images for scanned BD pages.
  4. Emit a structured per-page / per-panel text dump consumable by DeepSeek.
"""
from dataclasses import dataclass
from pathlib import Path


@dataclass
class PageScript:
    page_number: int
    raw_text: str


def extract(pdf_path: Path) -> list[PageScript]:
    """Return one ``PageScript`` per page in the input PDF."""
    raise NotImplementedError
