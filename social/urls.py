from django.urls import path
from . import views

urlpatterns = [
    path('generate-post/', views.GeneratePostAPIView.as_view(), name='generate_post'),
]
