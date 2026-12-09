from pypdf import PdfReader
from app.preprocessing.text_preprocessor import (
    preprocess_text
)


def read_pdf(file):

    reader = PdfReader(file)

    text = ""

    for page in reader.pages:
        extracted_text = page.extract_text()

        if extracted_text:
            text += extracted_text + "\n"

    return preprocess_text(text)