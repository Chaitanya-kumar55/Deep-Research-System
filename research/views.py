from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import RetrieveAPIView
from rest_framework.permissions import AllowAny

from django.contrib.auth.models import User

from .models import ResearchSession
from .serializers import ResearchSessionSerializer
from .tasks import run_research_task


class StartResearchAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        query = request.data.get("query")

        if not query:
            return Response(
                {"error": "query is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Temporary user for development
        user = User.objects.first()

        session = ResearchSession.objects.create(
            user=user,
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
    queryset = ResearchSession.objects.all()
    serializer_class = ResearchSessionSerializer
    lookup_field = "id"
