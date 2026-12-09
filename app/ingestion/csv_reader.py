import pandas as pd
from loguru import logger

from app.preprocessing.tabular_preprocessor import (
    dataframe_to_text
)

from app.preprocessing.text_preprocessor import (
    preprocess_text
)


def read_csv(file):

    df = pd.read_csv(file)

    logger.info(
    f"Converting tabular data to text | Rows={len(df)} | Columns={len(df.columns)}"
)

    text = dataframe_to_text(df)

    return preprocess_text(text)