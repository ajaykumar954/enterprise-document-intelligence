from app.preprocessing.text_preprocessor import (
    preprocess_text
)

def read_text(file):

    return preprocess_text(file.read().decode("utf-8"))