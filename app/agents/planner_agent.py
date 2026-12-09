from app.utils.logger import logger

def planner_agent(state):
    """
    Planner agent determines user intent
    and decides what kind of reasoning
    workflow is needed.
    """

    query = state["query"].lower()

    intent_mapping = {
        "summarization": [
            "summary",
            "summarize",
            "summarise",
            "brief",
            "overview",
            "gist"
        ],

        "comparison": [
            "compare",
            "difference",
            "versus",
            "vs"
        ],

        "creative": [
            "suggest",
            "idea",
            "name",
            "generate",
            "design",
            "create"
        ],

        "recommendation": [
            "recommend",
            "improve",
            "better",
            "best",
            "enhance"
        ],

        "explanation": [
            "explain",
            "describe",
            "how",
            "why"
        ]
    }

    intent = "factual"

    for category, keywords in intent_mapping.items():

        if any(
            keyword in query
            for keyword in keywords
        ):
            intent = category
            break
    
    logger.info(
    f"Query='{query}' | Intent='{intent}'"
    )

    return {
        "intent": intent
    }