from loguru import logger
import re


def preprocess_text(text: str) -> str:

    original_length = len(text)

    if not text:
        logger.warning(
            "Empty text received for preprocessing."
        )
        return ""

    text = text.replace("\r", " ")
    text = text.replace("\n", " ")

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    text = text.strip()

    logger.info(
        f"Preprocessing completed | "
        f"Original Length={original_length} | "
        f"Processed Length={len(text)}"
    )

    return text