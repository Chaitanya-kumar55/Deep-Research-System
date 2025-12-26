"""
This file is responsible for running the Open Deep Research agent.
We do NOT modify the agent itself.
"""

from open_deep_research.src.graph import create_graph


def run_deep_research(query: str, extra_context: str = "") -> dict:
    """
    Runs the Open Deep Research LangGraph workflow.
    """

    graph = create_graph()

    input_data = {
        "query": query,
        "extra_context": extra_context,
    }

    result = graph.invoke(input_data)

    return {
        "report": result.get("final_report", ""),
        "summary": result.get("summary", ""),
        "sources": result.get("sources", []),
    }
