from django.contrib.auth.models import User
from django.db import models


class UserFile(models.Model):
    """Загруженный файл и результат обработки."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="files")
    file = models.FileField(upload_to="uploads/%Y/%m/")
    line_count = models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
