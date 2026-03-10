from django.urls import path
from . import views

urlpatterns = [
    path('', views.content_dashboard, name='content_dashboard'),
    path('schedule/<int:post_id>/', views.schedule_post, name='schedule_post'),
    path('performance/<int:post_id>/', views.simulate_performance_update, name='simulate_performance_update'),
]
