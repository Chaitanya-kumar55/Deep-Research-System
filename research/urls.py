from django.urls import path
from .views import StartResearchAPIView, ResearchStatusAPIView

urlpatterns = [
    path("research/", StartResearchAPIView.as_view(), name="start-research"),
    path("research/<int:id>/", ResearchStatusAPIView.as_view(), name="research-status"),
]
