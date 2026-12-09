from django.apps import AppConfig


class LearningLogsConfig(AppConfig):
    """Configuration for the learning_logs application."""
    # The default primary key field type for models in this application.
    default_auto_field = 'django.db.models.BigAutoField'
    # The name of the application.
    name = "learning_logs"
