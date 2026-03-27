import pytesseract
from pdf2image import convert_from_path

def pdf_to_text(pdf_file):
    pages = convert_from_path(pdf_file)
    text = ""
    for page in pages:
        text += pytesseract.image_to_string(page, lang='fra')
    return text