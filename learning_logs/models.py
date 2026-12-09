"""Software Technology II Lesson 13:Part 1: Django Web Application
! python 3.13.7
Code Author:Patricia Wimbish
ReleaseDate: November 30, 2026
Description: This program demonstrates the models for the learning_logs app."""

# Import the models module from Django.

from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Topic(models.Model):
    """A topic the user is learning about."""
    # The text of the topic being learned.
    text = models.CharField(max_length=200)
    # The user who owns this topic.
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    # The date and time when the topic was added.
    date_added = models.DateTimeField(auto_now_add=True)
    # Display the topic as a string.
    def __str__(self):
        # Return a string representation of the topic.
        return self.text

# Model for an entry related to a topic.
class Entry(models.Model):
    """Something specific learned about a topic."""
    # The topic this entry is related to.
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    # The text of the entry.
    text = models.TextField()
    # The date and time when the entry was added.
    date_added = models.DateTimeField(auto_now_add=True)
    # Display the entry as a string.
    class Meta:
        verbose_name_plural = 'entries'

    # Display the entry as a string.
    def __str__(self):
        # Return a string representation of the entry.
        return f"{self.text[:50]}..."   