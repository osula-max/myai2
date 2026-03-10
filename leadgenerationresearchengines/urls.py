from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.unified_dashboard, name='unified_dashboard'),
    # API for n8n/Clay
    path('api/enrich/<int:pk>/', views.update_candidate_enrichment, name='api_enrich_candidate'),
]
