from django.db import models


class Item(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class SignalLog(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name="signal_logs")
    message = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message
