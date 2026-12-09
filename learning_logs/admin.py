"""Software Technology II Lesson 13:Part 1: Django Web Application
! python 3.13.7
Code Author:Patricia Wimbish
ReleaseDate: November 30, 2026
Description: This program demonstrates the admin configuration for the learning_logs app."""

# Import the admin module from Django.
from django.contrib import admin

# Register your models here.

from .models import Topic, Entry

# Register the Topic model with the admin site.
admin.site.register(Topic) 
# Register the Entry model with the admin site.
admin.site.register(Entry)