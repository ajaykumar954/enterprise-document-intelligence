from app.utils.logger import logger

def validator_agent(state):
    """
    Validator agent checks answer quality
    and retrieval confidence before
    returning final response.
    """

    answer = state.get("answer", "").strip()

    retrieval_scores = state.get(
        "retrieval_scores",
        []
    )

    # Empty answer check
    if not answer:

        logger.warning(
            "Validator: Empty answer generated"
        )

        return {
            "answer":
            "I could not generate an answer."
        }

    # Retrieval confidence check
    if retrieval_scores:

        best_score = min(
            retrieval_scores
        )

        THRESHOLD = 2.5

        logger.info(
            f"Validator: Best retrieval score={best_score:.4f}"
        )

        if best_score > THRESHOLD:

            logger.warning(
                f"Validator: Answer rejected. "
                f"Score {best_score:.4f} "
                f"above threshold {THRESHOLD}"
            )

            return {
                "answer":
                "I could not find sufficient information in the uploaded documents to answer this question. "
                "To maintain response reliability, the system only generates answers when relevant supporting content is retrieved from the knowledge base."
            }

    logger.info(
        "Validator: Answer approved"
    )

    return {
        "answer": answer
    }