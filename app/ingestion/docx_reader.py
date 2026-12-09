from docx import Document
from app.preprocessing.text_preprocessor import (
    preprocess_text )


def read_docx(file):

    doc = Document(file)

    text = []

    for paragraph in doc.paragraphs:
        text.append(paragraph.text)

    return preprocess_text("\n".join(text))