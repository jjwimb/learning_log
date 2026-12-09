"""Software Technology II Lesson 14:Part 2: Django Web Application - User Accounts Styling and Deploying an Application
! python 3.13.7
Code Author:Patricia Wimbish
ReleaseDate: December 9, 2026
Description: This program demonstrates the forms configuration for the learning_logs app."""

# Import the necessary Django forms module and the models for the learning_logs app.
from django import forms
# Define the forms for the Topic and Entry models.
from .models import Topic, Entry

# Form for creating and editing Topic instances.
class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['text']
        labels = {'text': ''}

# Form for creating and editing Entry instances.
class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text': ''}
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}