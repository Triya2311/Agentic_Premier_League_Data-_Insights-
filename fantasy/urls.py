from django.urls import path
from . import views

urlpatterns = [
    path('', views.fantasy_view, name='fantasy'),
]
