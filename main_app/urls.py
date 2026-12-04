# main_app/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # Matches the root URL (e.g., http://127.0.0)
]