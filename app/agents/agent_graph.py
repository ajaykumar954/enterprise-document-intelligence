from typing import TypedDict

from langgraph.graph import (
    StateGraph,
    END
)

from app.agents.planner_agent import (
    planner_agent
)

from app.agents.retrieval_agent import (
    retrieval_agent
)

from app.agents.reasoning_agent import (
    reasoning_agent
)

from app.agents.validator_agent import (
    validator_agent
)


class AgentState(TypedDict):

    query: str
    vector_store: object
    retrieved_docs: list
    retrieval_scores: list
    intent: str
    answer: str


def build_graph():
    """
    Builds LangGraph workflow
    for agentic RAG.
    """

    graph = StateGraph(
        AgentState
    )

    # Add agents (nodes)

    graph.add_node(
        "planner",
        planner_agent
    )

    graph.add_node(
        "retriever",
        retrieval_agent
    )

    graph.add_node(
        "reasoner",
        reasoning_agent
    )

    graph.add_node(
        "validator",
        validator_agent
    )

    # Entry point

    graph.set_entry_point(
        "planner"
    )

    # Workflow edges

    graph.add_edge(
        "planner",
        "retriever"
    )

    graph.add_edge(
        "retriever",
        "reasoner"
    )

    graph.add_edge(
        "reasoner",
        "validator"
    )

    graph.add_edge(
        "validator",
        END
    )

    return graph.compile()