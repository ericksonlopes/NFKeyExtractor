import re
from typing import Optional

from src.domain.models.nfe_entity import NFeEntity


class NFExtractor:
    """Simple extractor for electronic invoices that accepts PDF bytes and searches for a 44-digit key."""

    def __init__(self, pdf_bytes: bytes):
        if not isinstance(pdf_bytes, (bytes, bytearray)):
            raise TypeError("pdf_bytes deve ser 'bytes' ou 'bytearray'")
        self.pdf_bytes = bytes(pdf_bytes)
        self._text: Optional[str] = None

    def read_pdf(self) -> str:
        """Read the PDF from bytes and return the concatenated text of all pages."""
        try:
            import fitz as _fitz
        except Exception as exc:
            raise RuntimeError("PyMuPDF (fitz) não está disponível: instale 'pymupdf' para ler PDFs") from exc

        doc = _fitz.open(stream=self.pdf_bytes, filetype="pdf")
        try:
            texto = "\n".join(page.get_text() for page in doc)
        finally:
            doc.close()
        self._text = texto
        return texto

    def extract_chave(self, text: Optional[str] = None) -> Optional[str]:
        """Extract the access key (44 digits) from the provided text or from the PDF."""
        if text is None:
            text = self._text or self.read_pdf()

        if not text:
            return None

        # Normalize whitespace and search for a 44-digit sequence (digits may have optional spaces)
        t = re.sub(r"[ \t]+", " ", text)
        match = re.search(r"((?:\d\s?){44})", t)
        if not match:
            return None
        # Remove any spaces from the matched key
        return re.sub(r"\s+", "", match.group(1))

    def parse(self) -> NFeEntity:
        """Run the extraction and return an `NFeEntity` (chave_acesso may be None)."""
        chave = self.extract_chave()

        return NFeEntity(chave_acesso=chave)
