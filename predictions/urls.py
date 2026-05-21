from django.urls import path
from . import views

urlpatterns = [
    path('win-probability/', views.WinProbabilityAPIView.as_view(), name='win_probability'),
    path('momentum/', views.MomentumAPIView.as_view(), name='momentum'),
    path('pressure/', views.PressureIndexAPIView.as_view(), name='pressure'),
]
