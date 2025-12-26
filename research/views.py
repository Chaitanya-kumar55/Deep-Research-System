from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import RetrieveAPIView, ListAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated

from django.contrib.auth.models import User

from .models import ResearchSession
from .serializers import ResearchSessionSerializer
from .tasks import run_research_task


class StartResearchAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        query = request.data.get("query")

        if not query:
            return Response(
                {"error": "query is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        session = ResearchSession.objects.create(
            user=request.user,
            query=query,
            status="PENDING",
        )

        run_research_task.delay(session.id)

        return Response(
            {
                "research_id": session.id,
                "status": "PENDING",
            },
            status=status.HTTP_201_CREATED,
        )


class ResearchStatusAPIView(RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    queryset = ResearchSession.objects.all()
    serializer_class = ResearchSessionSerializer
    lookup_field = "id"


class MyResearchListAPIView(ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ResearchSessionSerializer

    def get_queryset(self):
        return ResearchSession.objects.filter(
            user=self.request.user
        ).order_by("-created_at")

from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated

class ResearchHistoryAPIView(ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ResearchSessionSerializer

    def get_queryset(self):
        return ResearchSession.objects.filter(
            user=self.request.user
        ).order_by("-created_at")
