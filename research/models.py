from django.db import models
from django.contrib.auth.models import User


class ResearchSession(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("RUNNING", "Running"),
        ("COMPLETED", "Completed"),
        ("FAILED", "Failed"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    query = models.TextField()

    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="children",
    )

    final_report = models.JSONField(null=True, blank=True)
    sources = models.JSONField(null=True, blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    trace_id = models.CharField(max_length=100, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"ResearchSession {self.id} - {self.status}"


class ResearchSummary(models.Model):
    research = models.OneToOneField(
        ResearchSession,
        on_delete=models.CASCADE,
        related_name="summary",
    )
    summary = models.TextField()

    def __str__(self):
        return f"Summary for Research {self.research.id}"


class ResearchReasoning(models.Model):
    research = models.OneToOneField(
        ResearchSession,
        on_delete=models.CASCADE,
        related_name="reasoning",
    )
    reasoning = models.JSONField()

    def __str__(self):
        return f"Reasoning for Research {self.research.id}"


class UploadedDocument(models.Model):
    research = models.ForeignKey(
        ResearchSession,
        on_delete=models.CASCADE,
        related_name="documents",
    )
    file = models.FileField(upload_to="uploads/")
    extracted_text = models.TextField()
    summary = models.TextField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Document for Research {self.research.id}"


class ResearchCost(models.Model):
    research = models.OneToOneField(
        ResearchSession,
        on_delete=models.CASCADE,
        related_name="cost",
    )
    input_tokens = models.IntegerField()
    output_tokens = models.IntegerField()
    total_cost_usd = models.FloatField()

    def __str__(self):
        return f"Cost for Research {self.research.id}"
