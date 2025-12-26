from celery import shared_task
from django.utils import timezone
from research.models import (
    ResearchSession,
    ResearchSummary,
    ResearchReasoning,
    ResearchCost,
)

@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=180, retry_kwargs={"max_retries": 3})
def run_research_task(self, session_id):
    session = ResearchSession.objects.get(id=session_id)

    # mark as running
    session.status = "RUNNING"
    session.started_at = timezone.now()
    session.save()

    # ---- SIMULATED RESEARCH OUTPUT ----
    summary_text = "This is a test research summary."
    reasoning_json = {"steps": ["step1", "step2"]}
    final_report = {"message": "Research completed successfully."}

    # ---- SAVE RELATED MODELS CORRECTLY ----
    ResearchSummary.objects.update_or_create(
        research=session,
        defaults={"summary": summary_text},
    )

    ResearchReasoning.objects.update_or_create(
        research=session,
        defaults={"reasoning": reasoning_json},
    )

    ResearchCost.objects.update_or_create(
        research=session,
        defaults={
            "input_tokens": 100,
            "output_tokens": 200,
            "total_cost_usd": 0.01,
        },
    )

    # ---- FINALIZE SESSION ----
    session.final_report = final_report
    session.status = "COMPLETED"
    session.completed_at = timezone.now()
    session.save()

    return final_report
