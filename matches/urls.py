from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('match/live/', views.live_dashboard_view, name='live_dashboard'),
    path('match/<int:pk>/live/', views.live_dashboard_view, name='match_live'),
    path('match/<int:pk>/summary/', views.final_summary_view, name='match_summary'),
]
