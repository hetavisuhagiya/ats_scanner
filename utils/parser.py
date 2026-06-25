import os
import io
import pytesseract
from pdf2image import convert_from_bytes
from PyPDF2 import PdfReader
import shutil


# Only set a Windows-specific tesseract path if it exists or a user provided one
tess_cmd_env = os.environ.get("TESSERACT_CMD") or os.environ.get("TESSERACT_PATH")
if tess_cmd_env and os.path.exists(tess_cmd_env):
    pytesseract.pytesseract.tesseract_cmd = tess_cmd_env
else:
    # common Windows default path — only set if file exists
    default_win_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.exists(default_win_path):
        pytesseract.pytesseract.tesseract_cmd = default_win_path


def extract_text(pdf_file):
    """Extract text from a PDF file-like object.

    Strategy:
    1. Try `PyPDF2` text extraction first (works for digital/text PDFs).
    2. If that returns no text, attempt image-based OCR via `pdf2image` + `pytesseract`.
       This requires `poppler` (for pdf2image) and `tesseract` (for pytesseract).
    3. Provide clear error details if neither method succeeds.
    """
    data = pdf_file.read()

    # First: try PyPDF2 for embedded text (no external binaries required)
    pypdf_err_msg = None
    try:
        reader = PdfReader(io.BytesIO(data))
        pages_text = []
        for page in reader.pages:
            try:
                page_text = page.extract_text()
            except Exception:
                page_text = None
            if page_text:
                pages_text.append(page_text)

        if pages_text:
            return "\n".join(pages_text)
    except Exception as pypdf_err:
        pypdf_err_msg = str(pypdf_err)

    # If PyPDF2 didn't produce text, try image-based OCR (requires poppler + tesseract).
    # Only attempt OCR if poppler is actually available (via POPPLER_PATH or pdftoppm/pdftocairo on PATH).
    pdf2img_err_msg = None
    poppler_path = os.environ.get("POPPLER_PATH")
    try:
        poppler_available = False
        if poppler_path and os.path.exists(poppler_path):
            poppler_available = True
        else:
            # check for common poppler binaries on PATH
            if shutil.which("pdftoppm") or shutil.which("pdftocairo"):
                poppler_available = True

        if not poppler_available:
            pdf2img_err_msg = (
                "Poppler not found (no POPPLER_PATH and pdftoppm/pdftocairo not on PATH); skipping OCR."
            )
        else:
            if poppler_path and os.path.exists(poppler_path):
                images = convert_from_bytes(data, poppler_path=poppler_path)
            else:
                images = convert_from_bytes(data)

            text = ""
            for image in images:
                try:
                    text += pytesseract.image_to_string(image)
                except Exception:
                    continue

            if text.strip():
                return text
    except Exception as pdf2img_err:
        pdf2img_err_msg = str(pdf2img_err)

    # Neither method succeeded — prepare informative error
    msg = (
        "Unable to extract text from PDF. If the PDF is a scanned image, OCR requires "
        "tesseract and poppler to be installed on the host. For digital PDFs, ensure the file "
        "is not corrupted."
    )
    details = []
    if pypdf_err_msg:
        details.append(f"PyPDF2 error: {pypdf_err_msg}")
    if pdf2img_err_msg:
        details.append(f"pdf2image/ocr error: {pdf2img_err_msg}")
    if details:
        msg = msg + " Details: " + " | ".join(details)

    raise RuntimeError(msg)