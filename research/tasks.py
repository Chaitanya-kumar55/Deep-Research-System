from celery import shared_task

from research.services.research_engine import perform_research
from research.models import (
    ResearchSession,
    ResearchSummary,
    ResearchReasoning,
    ResearchCost,
)

@shared_task(bind=True, autoretry_for=(Exception,), retry_kwargs={"max_retries": 3, "countdown": 180})
def run_research_task(self, session_id):
    session = ResearchSession.objects.get(id=session_id)

    session.status = "RUNNING"
    session.save()

    result = perform_research(session.query)

    ResearchSummary.objects.update_or_create(
        research=session,
        defaults={"summary": result["summary"]},
    )

    ResearchReasoning.objects.update_or_create(
        research=session,
        defaults={"reasoning": result["reasoning"]},
    )

    ResearchCost.objects.update_or_create(
        research=session,
        defaults=result["cost"],
    )

    session.sources = result["sources"]
    session.final_report = result["final_report"]
    session.status = "COMPLETED"
    session.save()

    return result["final_report"]
