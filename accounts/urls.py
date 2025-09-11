"""Defines the URLs for the accounts app"""
from django.urls import path, include

from . import views

app_name = 'accounts'
urlpatterns = [
    # Include default django urls
    path('', include('django.contrib.auth.urls')),

    # Path to register a new user
    path('register/', views.register, name='register'),
]