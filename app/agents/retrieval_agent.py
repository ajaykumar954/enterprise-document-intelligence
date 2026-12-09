from app.rag.retriever import (
    retrieve_documents
)
from app.utils.logger import logger


def retrieval_agent(state):
    """
    Retrieval agent performs semantic search
    against the vector database and retrieves
    relevant document chunks.
    """

    docs, score_results = retrieve_documents(
        state["vector_store"],
        state["query"]
    )

    scores = []

    if score_results:

        for doc, score in score_results:

            scores.append(score)

    if scores:

        logger.info(
            f"Retrieved {len(docs)} chunks using MMR | "
            f"Top score={scores[0]:.4f}"
        )

    else:

        logger.warning(
            f"Retrieved {len(docs)} chunks using MMR | "
            f"No similarity score available"
        )

    return {
        "retrieved_docs": docs,
        "retrieval_scores": scores
    }