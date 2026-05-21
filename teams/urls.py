from django.urls import path
from . import views

urlpatterns = [
    path('', views.TeamListView.as_view(), name='team_list'),
    path('<int:pk>/', views.TeamDetailView.as_view(), name='team_detail'),
    path('<int:pk>/stats/', views.TeamStatsView.as_view(), name='team_stats'),
]
