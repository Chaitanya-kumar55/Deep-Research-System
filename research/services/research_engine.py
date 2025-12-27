from langsmith import traceable

@traceable(name="DeepResearchPipeline")
def perform_research(query: str):
    summary = generate_summary(query)
    reasoning = generate_reasoning(query)
    final_report = generate_final_report(summary, reasoning)

    return {
        "summary": summary,
        "reasoning": reasoning,
        "final_report": final_report,
        "sources": [],
        "cost": {
            "input_tokens": 100,
            "output_tokens": 200,
            "total_cost_usd": 0.01,
        },
    }


@traceable(name="GenerateSummary")
def generate_summary(query):
    return "This is a test research summary."


@traceable(name="GenerateReasoning")
def generate_reasoning(query):
    return ""


@traceable(name="GenerateFinalReport")
def generate_final_report(summary, reasoning):
    return {"message": "Research completed successfully."}
