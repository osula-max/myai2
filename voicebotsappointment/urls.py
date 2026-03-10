from django.urls import path
from . import views

urlpatterns = [
    path('trigger/<int:lead_id>/', views.trigger_voice_call, name='trigger_voice_call'),
    path('webhook/', views.voice_webhook, name='voice_webhook'),
]
