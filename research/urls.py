from django.urls import path
from .views import (
    StartResearchAPIView,
    ResearchStatusAPIView,
    ResearchHistoryAPIView,
)

urlpatterns = [
    path("research/", StartResearchAPIView.as_view()),
    path("research/<int:id>/", ResearchStatusAPIView.as_view()),
    path("research/history/", ResearchHistoryAPIView.as_view()),
]
