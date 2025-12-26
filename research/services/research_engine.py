def perform_research(query):
    return {
        "summary": f"Summary of: {query}",
        "reasoning": {
            "steps": [
                "Parsed query",
                "Identified key concepts",
                "Generated explanation",
            ]
        },
        "final_report": {
            "answer": f"{query} explained in simple terms."
        },
        "sources": [
            {"title": "Wikipedia", "url": "https://en.wikipedia.org"}
        ],
        "cost": {
            "input_tokens": 120,
            "output_tokens": 250,
            "total_cost_usd": 0.02,
        },
    }
