from django.apps import AppConfig


class SignalDemoConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "signal_demo"

    def ready(self):
        # Import receivers so they are registered when Django starts.
        from . import signals  # noqa: F401
