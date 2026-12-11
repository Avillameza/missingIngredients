# main_app/models.py
from django.db import models

class ApplicationLog(models.Model):
    # This automatically generates an auto-incrementing ID primary key column
    title = models.CharField(max_length=200)
    view_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - Views: {self.view_count}"
