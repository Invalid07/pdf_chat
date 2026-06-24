import fitz
import pytesseract
from PIL import Image
import io
from typing import List, Tuple

class PDFProcessor:
    def __init__(self):
        self.pdf_data = {}

    def extract_text_from_pdf(self, pdf_path: str) -> Tuple[str, List[dict]]:
        """Extract text from PDF with OCR for scanned pages."""
        try:
            doc = fitz.open(pdf_path)
            full_text = ""
            chunks = []

            for page_num, page in enumerate(doc):
                # Try to extract text directly
                text = page.get_text()

                # If text is minimal, treat as scanned and use OCR
                if len(text.strip()) < 50:
                    text = self._ocr_page(page)

                full_text += text + f"\n[Page {page_num + 1}]\n"

                chunks.append({
                    "page": page_num + 1,
                    "text": text,
                    "source": pdf_path
                })

            doc.close()
            return full_text, chunks
        except Exception as e:
            raise Exception(f"Error processing PDF: {str(e)}")

    def _ocr_page(self, page) -> str:
        """Apply OCR to a page using Tesseract."""
        try:
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            img_data = pix.tobytes("ppm")
            img = Image.open(io.BytesIO(img_data))
            text = pytesseract.image_to_string(img)
            return text
        except Exception as e:
            return f"[OCR Error: {str(e)}]"

    def chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        """Split text into overlapping chunks."""
        chunks = []
        start = 0

        while start < len(text):
            end = min(start + chunk_size, len(text))
            chunks.append(text[start:end])
            start += chunk_size - overlap

        return chunks
