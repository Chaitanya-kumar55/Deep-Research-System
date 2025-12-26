from rest_framework import serializers

from .models import (
    ResearchSession,
    ResearchSummary,
    ResearchReasoning,
    ResearchCost,
)


class ResearchSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = ResearchSummary
        fields = ["summary"]


class ResearchReasoningSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResearchReasoning
        fields = ["reasoning"]


class ResearchCostSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResearchCost
        fields = [
            "input_tokens",
            "output_tokens",
            "total_cost_usd",
        ]


class ResearchSessionSerializer(serializers.ModelSerializer):
    summary = ResearchSummarySerializer(read_only=True)
    reasoning = ResearchReasoningSerializer(read_only=True)
    cost = ResearchCostSerializer(read_only=True)

    class Meta:
        model = ResearchSession
        fields = [
            "id",
            "query",
            "status",
            "final_report",
            "sources",
            "trace_id",
            "created_at",
            "updated_at",
            "summary",
            "reasoning",
            "cost",
        ]
