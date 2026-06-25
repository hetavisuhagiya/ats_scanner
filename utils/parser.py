import pytesseract
from pdf2image import convert_from_bytes

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def extract_text(pdf_file):

    images = convert_from_bytes(
        pdf_file.read()
    )

    text = ""

    for image in images:
        text += pytesseract.image_to_string(image)

    return text