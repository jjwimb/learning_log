"""Software Technology II Lesson 13:Part 1: Django Web Application
! python 3.13.7
Code Author:Patricia Wimbish
ReleaseDate: November 30, 2026
Description: This program demonstrates user account management in the Django web application."""

"""Defines URL patterns for accounts."""
# URL configuration for the accounts app.
from django.urls import path, include
# Import views from the current app.
from . import views

# Define the app name and URL patterns for the accounts app.
app_name = 'accounts'
urlpatterns = [
    # Include default auth urls.
    path('', include('django.contrib.auth.urls')),
    # Registration page.
    path('register/', views.register, name='register'),
]