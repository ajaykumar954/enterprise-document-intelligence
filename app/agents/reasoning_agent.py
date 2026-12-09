from app.rag.rag_pipeline import (
    generate_answer
)

from app.utils.logger import logger


def reasoning_agent(state):
    """
    Reasoning agent generates a grounded
    response using retrieved documents
    and query intent.
    """

    logger.info("Reasoning Agent Started")

    logger.info(
        f"Generating answer using {len(state['retrieved_docs'])} retrieved chunks"
    )

    answer = generate_answer(
        query=state["query"],
        retrieved_docs=state["retrieved_docs"],
        intent=state["intent"]
        )
    
    logger.info("Reasoning Agent Completed")

    return {
        "answer": answer
    }