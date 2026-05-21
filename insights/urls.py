from django.urls import path
from . import views

urlpatterns = [
    path('', views.insights_page_view, name='insights_list'),
]
