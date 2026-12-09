from loguru import logger
import os
import sys

os.makedirs(
    "logs",
    exist_ok=True
)

logger.remove()

logger.add(
    sys.stdout,
    level="INFO",
    format=(
        "[RAG] "
        "{time:YYYY-MM-DD HH:mm:ss} | "
        "{level} | "
        "{message}"
    )
)

logger.add(
    "logs/app.log",
    rotation="10 MB",
    retention="10 days",
    level="INFO",
    enqueue=True,
    format=(
        "{time:YYYY-MM-DD HH:mm:ss} | "
        "{level} | "
        "{name}:{function}:{line} | "
        "{message}"
    )
)